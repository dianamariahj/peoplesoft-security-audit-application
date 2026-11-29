"""
Database Architecture - Portfolio Example

Project: PeopleSoft Security Audit
Version: 1.0.0

Demonstrates versioned source snapshots, relational integrity,
historical audit evidence, and explicit review confirmation.

This simplified example uses an in-memory SQLite database
and fictional data. It does not access the operational
application database or institutional information.
"""

import sqlite3
from contextlib import closing
from datetime import datetime, timezone


def create_database():
    """Initialize an isolated demonstration database."""

    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")

    db.executescript("""
        CREATE TABLE source_snapshots (
            id INTEGER PRIMARY KEY,
            source_type TEXT NOT NULL
                CHECK(source_type IN ('assignments', 'setups')),
            imported_at TEXT NOT NULL,
            UNIQUE(id, source_type)
        );

        CREATE TABLE active_sources (
            source_type TEXT PRIMARY KEY,
            snapshot_id INTEGER NOT NULL,
            FOREIGN KEY(snapshot_id, source_type)
                REFERENCES source_snapshots(id, source_type)
        );

        CREATE TABLE snapshot_roles (
            snapshot_id INTEGER NOT NULL
                REFERENCES source_snapshots(id),
            subject_key TEXT NOT NULL,
            role_name TEXT NOT NULL,
            PRIMARY KEY(snapshot_id, subject_key, role_name)
        );

        CREATE TABLE audit_records (
            id INTEGER PRIMARY KEY,
            subject_key TEXT NOT NULL,

            assignment_snapshot_id INTEGER NOT NULL
                REFERENCES source_snapshots(id)
                ON DELETE RESTRICT,

            setup_snapshot_id INTEGER NOT NULL
                REFERENCES source_snapshots(id)
                ON DELETE RESTRICT,

            matched_count INTEGER NOT NULL
                CHECK(matched_count >= 0),

            missing_count INTEGER NOT NULL
                CHECK(missing_count >= 0),

            additional_count INTEGER NOT NULL
                CHECK(additional_count >= 0),

            review_status TEXT NOT NULL
                DEFAULT 'needs_review'
                CHECK(review_status IN (
                    'needs_review', 'reviewed'
                )),

            authorization_confirmed INTEGER NOT NULL
                DEFAULT 0
                CHECK(authorization_confirmed IN (0, 1)),

            CHECK(
                review_status != 'reviewed'
                OR authorization_confirmed = 1
            )
        );

        CREATE TABLE audit_role_evidence (
            audit_id INTEGER NOT NULL
                REFERENCES audit_records(id)
                ON DELETE CASCADE,

            classification TEXT NOT NULL
                CHECK(classification IN (
                    'matched', 'missing', 'additional'
                )),

            role_name TEXT NOT NULL,

            PRIMARY KEY(
                audit_id,
                classification,
                role_name
            )
        );

        CREATE INDEX idx_snapshot_roles
            ON snapshot_roles(snapshot_id, subject_key);

        CREATE INDEX idx_audit_subject
            ON audit_records(subject_key);
    """)

    return db


def import_snapshot(db, source_type, assignments):
    """Create a new source version without replacing old data."""

    timestamp = datetime.now(timezone.utc).isoformat()

    with db:
        cursor = db.execute(
            """
            INSERT INTO source_snapshots (
                source_type, imported_at
            )
            VALUES (?, ?)
            """,
            (source_type, timestamp),
        )

        snapshot_id = cursor.lastrowid

        db.executemany(
            """
            INSERT INTO snapshot_roles (
                snapshot_id, subject_key, role_name
            )
            VALUES (?, ?, ?)
            """,
            [
                (snapshot_id, subject, role)
                for subject, roles in assignments.items()
                for role in sorted(set(roles))
            ],
        )

        # Update the active reference, not historical data.
        db.execute(
            """
            INSERT INTO active_sources (
                source_type, snapshot_id
            )
            VALUES (?, ?)
            ON CONFLICT(source_type)
            DO UPDATE SET
                snapshot_id = excluded.snapshot_id
            """,
            (source_type, snapshot_id),
        )

    return snapshot_id


def get_active_snapshot(db, source_type):
    """Retrieve the currently active source version."""

    row = db.execute(
        """
        SELECT snapshot_id
        FROM active_sources
        WHERE source_type = ?
        """,
        (source_type,),
    ).fetchone()

    if row is None:
        raise ValueError("Required source is unavailable.")

    return row[0]


def get_roles(db, snapshot_id, subject_key):
    """Retrieve roles from a specific historical snapshot."""

    rows = db.execute(
        """
        SELECT role_name
        FROM snapshot_roles
        WHERE snapshot_id = ?
        AND subject_key = ?
        """,
        (snapshot_id, subject_key),
    )

    return {row[0] for row in rows}


def save_audit(db, subject_key, setup_key):
    """Save comparison results with their original source versions."""

    with db:
        db.execute("BEGIN IMMEDIATE")

        assignment_id = get_active_snapshot(
            db, "assignments"
        )

        setup_id = get_active_snapshot(
            db, "setups"
        )

        actual = get_roles(
            db, assignment_id, subject_key
        )

        expected = get_roles(
            db, setup_id, setup_key
        )

        if not actual or not expected:
            raise ValueError(
                "Demo subject or setup has no available roles."
            )

        evidence = {
            "matched": actual & expected,
            "missing": expected - actual,
            "additional": actual - expected,
        }

        cursor = db.execute(
            """
            INSERT INTO audit_records (
                subject_key,
                assignment_snapshot_id,
                setup_snapshot_id,
                matched_count,
                missing_count,
                additional_count
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                subject_key,
                assignment_id,
                setup_id,
                len(evidence["matched"]),
                len(evidence["missing"]),
                len(evidence["additional"]),
            ),
        )

        audit_id = cursor.lastrowid

        db.executemany(
            """
            INSERT INTO audit_role_evidence (
                audit_id, classification, role_name
            )
            VALUES (?, ?, ?)
            """,
            [
                (audit_id, category, role)
                for category, roles in evidence.items()
                for role in sorted(roles)
            ],
        )

    return audit_id


def get_audit_evidence(db, audit_id):
    """Retrieve previously saved comparison evidence."""

    return db.execute(
        """
        SELECT classification, role_name
        FROM audit_role_evidence
        WHERE audit_id = ?
        ORDER BY classification, role_name
        """,
        (audit_id,),
    ).fetchall()


def complete_review(
    db,
    audit_id,
    *,
    authorization_confirmed=False,
):
    """Require explicit confirmation before completing a review."""

    if authorization_confirmed is not True:
        raise ValueError(
            "Independent authorization review is required."
        )

    with db:
        cursor = db.execute(
            """
            UPDATE audit_records
            SET review_status = 'reviewed',
                authorization_confirmed = 1
            WHERE id = ?
            """,
            (audit_id,),
        )

        if cursor.rowcount != 1:
            raise ValueError("Audit record not found.")


def main():
    """Demonstrate historical evidence preservation."""

    with closing(create_database()) as db:

        original_snapshot = import_snapshot(
            db,
            "assignments",
            {
                "demo_user": {
                    "VIEW_RECORDS",
                    "EDIT_RECORDS",
                }
            },
        )

        import_snapshot(
            db,
            "setups",
            {
                "DEMO_SETUP": {
                    "VIEW_RECORDS",
                    "EDIT_RECORDS",
                    "EXPORT_REPORTS",
                }
            },
        )

        audit_id = save_audit(
            db, "demo_user", "DEMO_SETUP"
        )

        original_evidence = get_audit_evidence(
            db, audit_id
        )

        print("DATABASE ARCHITECTURE DEMONSTRATION")
        print("=" * 45)

        print("\nOriginal audit evidence:")

        for category, role in original_evidence:
            print(f"  {category}: {role}")

        # Simulate a newer source import.
        new_snapshot = import_snapshot(
            db,
            "assignments",
            {
                "demo_user": {
                    "VIEW_RECORDS",
                    "EDIT_RECORDS",
                    "EXPORT_REPORTS",
                }
            },
        )

        historical_evidence = get_audit_evidence(
            db, audit_id
        )

        preserved = (
            original_evidence == historical_evidence
        )

        print("\nSNAPSHOT MANAGEMENT")
        print(f"Original snapshot: {original_snapshot}")
        print(f"New active snapshot: {new_snapshot}")
        print(f"Historical evidence preserved: {preserved}")

        assert preserved
        assert original_snapshot != new_snapshot

        # Confirm the original snapshot remains available.
        assert get_roles(
            db, original_snapshot, "demo_user"
        ) == {"VIEW_RECORDS", "EDIT_RECORDS"}

        # Simulate an independently verified review.
        complete_review(
            db,
            audit_id,
            authorization_confirmed=True,
        )

        status = db.execute(
            """
            SELECT review_status
            FROM audit_records
            WHERE id = ?
            """,
            (audit_id,),
        ).fetchone()[0]

        print(f"\nAudit review status: {status}")

        integrity = db.execute(
            "PRAGMA integrity_check"
        ).fetchone()[0]

        foreign_key_errors = db.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()

        assert integrity == "ok"
        assert not foreign_key_errors

        print(f"Database integrity: {integrity}")
        print("Foreign key validation: passed")

        print("\nDemonstration completed successfully.")


if __name__ == "__main__":
    main()

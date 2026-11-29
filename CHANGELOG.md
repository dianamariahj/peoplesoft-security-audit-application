# Changelog

All notable changes to the PeopleSoft Security Audit application will be documented in this file.

This project follows Semantic Versioning and uses a changelog structure inspired by [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

Future application enhancements are documented in the [Development Roadmap](ROADMAP.md).

## [1.0.0] - Initial Release

The initial release establishes a fully functional, cross-platform desktop application for PeopleSoft security access analysis, role comparison, access recertification, historical evidence management, and structured reporting.

### Added

#### Application Foundation

- Cross-platform desktop application built with Python and PySide6.
- Centralized navigation with six application modules.
- Consistent desktop interface and application branding.
- Custom application icons for macOS and Windows.
- Local SQLite database architecture.
- Separation of application binaries from persistent operational data.

#### Dashboard

- Centralized application overview.
- Imported user and role assignment statistics.
- Available role setup statistics.
- Latest source import information.
- Source data availability indicators.

#### Data Import

- Microsoft Excel user and role assignment imports.
- CSV role setup imports.
- Source data validation and normalization.
- Duplicate role assignment consolidation.
- Versioned source snapshots.
- Independent active source management.
- Import result summaries.
- Ability to clear active source references without deleting historical evidence.

#### Batch Audit

- Automated discovery across imported user populations.
- Individual role setup evaluation.
- Pair and multi-setup combination discovery.
- Bounded beam search for candidate group evaluation.
- Exact and partial role alignment detection.
- Candidate ranking and ambiguity detection.
- Searchable discovery results.
- Individual and consolidated role comparison evidence.
- Background processing with progress feedback.
- Explicit review confirmation before saving reviewed batch audit evidence.

#### Targeted Audit

- Individual user search and selection.
- Searchable role setup selection.
- Multiple role setup comparison.
- Unique expected role consolidation.
- Matched, missing, and additional role classification.
- Exact-match detection.
- Automatic preservation of pending review evidence.
- Equivalent audit record reuse.
- Reviewer note management.
- Explicit authorization confirmation.
- Unsaved note protection.

#### Audit Reports

- Centralized historical audit records.
- Targeted and batch audit identification.
- Searchable audit history.
- Review status tracking.
- Role comparison summaries.
- Saved reviewer note viewing.
- Individual and multiple record selection.
- Bulk review completion.
- Individual and bulk record deletion.
- Microsoft Excel reporting.
- Separate Audit Summary and Role Details worksheets.
- Formatted worksheets with filters and frozen headers.
- Formula-injection protection for exported text.

#### Settings and Database Maintenance

- Local SQLite database backup functionality.
- Database restoration functionality.
- Backup compatibility validation.
- Explicit restoration confirmation.
- Automatic safety backup before restoration.
- Application data refresh following successful restoration.
- Database maintenance and security guidance.

### Improved

#### Performance Optimization

- Introduced reusable role assignment signatures.
- Reduced repeated discovery calculations for equivalent user profiles.
- Implemented integer bitmask operations for role comparison.
- Introduced cached role setup combinations.
- Introduced cached candidate evaluations.
- Reduced redundant computation during role discovery.
- Preserved complete discovery result equivalence for the evaluated benchmark dataset.

#### Performance Results

| Metric | Result |
| --- | ---: |
| Users analyzed | 796 |
| Role setups | 42 |
| Role assignments | 13,650 |
| Original execution time | 36.99 seconds |
| Optimized execution time | 2.67 seconds |
| Relative speedup | 13.84x |
| Execution time reduction | 92.78% |
| Discovery result equivalence | Verified |

Detailed measurements and methodology are available in the [Performance Benchmarks](benchmarks/README.md).

### Security and Data Integrity

- Separation of technical role alignment from access authorization.
- Explicit authorization confirmation before completing reviews.
- Historical audit evidence linked to original source snapshots.
- Duplicate role elimination across overlapping role setups.
- Equivalent audit record reuse.
- Parameterized database queries.
- Relational database integrity constraints.
- Transaction-based database operations.
- Preservation of historical comparison evidence.
- Local processing without direct PeopleSoft connectivity.
- No automated access provisioning or permission modification.

### Testing and Validation

- Completed 67 automated regression tests on macOS.
- Completed 67 automated regression tests on Windows.
- Completed manual functional validation on both platforms.
- Verified optimized discovery result equivalence.
- Validated historical evidence preservation.
- Validated database backup and restoration.
- Validated packaged application execution.
- Validated distribution archive integrity.

### Deployment

#### macOS

- Created an Intel x86_64 application bundle.
- Packaged the application into a DMG distribution archive.
- Validated application startup and functionality.
- Verified ad hoc application signing.
- Verified DMG archive integrity.

#### Windows

- Created a Windows x64 standalone application.
- Implemented a portable ZIP distribution strategy.
- Validated application startup and functionality.
- Verified portable archive integrity.
- Validated execution on a second Windows computer.
- Validated desktop shortcut functionality.

### Documentation

- Application user guide.
- Technical design and maintenance guide.
- Release notes.
- Testing and validation report.
- Release checksum records.

### Known Limitations

- Native Apple Silicon builds have not been validated.
- Rosetta compatibility has not been independently verified.
- macOS Developer ID signing and notarization are not implemented.
- Windows Authenticode signing is not implemented.
- A traditional Windows installer is not provided.
- Automatic application updates are not implemented.
- Local database files and backups are not encrypted by the application.
- A comprehensive independent security assessment has not been performed.
- Role discovery recommendations require independent authorization review.

---

## Public Portfolio Milestone

The public GitHub repository was established to showcase the application's architecture, engineering techniques, development process, and validated capabilities.

This milestone documents the application without distributing its complete operational implementation.

### Added

- Project overview and technical documentation.
- Sanitized application screenshots.
- System architecture documentation.
- Application features documentation.
- Performance benchmark documentation.
- Testing and validation documentation.
- Deployment and release engineering documentation.
- Standalone role comparison example.
- Standalone role discovery example.
- Standalone performance optimization example.
- Standalone SQLite database architecture example.
- Automated pytest regression tests.
- Code sample execution instructions.

### Portfolio Validation

| Validation | Result |
| --- | --- |
| Standalone demonstration scripts | 4 successfully executed |
| Standalone automated tests | 13 passed |
| Standalone test execution time | 0.04 seconds |
| Synthetic benchmark comparisons | 40,000 |
| Synthetic benchmark speedup | 12.39x |
| Synthetic benchmark time reduction | 91.93% |
| Synthetic benchmark cache hit rate | 96% |
| Comparison result equivalence | Verified |

Standalone portfolio validation was completed on macOS using Python 3.11.7 and pytest 9.2.0.

The standalone benchmark and regression tests are separate from the full application benchmark and regression suite.

---

## Versioning Strategy

The application follows Semantic Versioning:

MAJOR.MINOR.PATCH

| Version Component | Purpose |
| --- | --- |
| MAJOR | Significant changes that introduce incompatible behavior |
| MINOR | New functionality that maintains compatibility |
| PATCH | Bug fixes and compatible maintenance improvements |

### Example Version Progression

| Version | Purpose |
| --- | --- |
| 1.0.0 | Initial application release |
| 1.0.1 | Maintenance or bug-fix release |
| 1.1.0 | Compatible feature enhancement release |
| 2.0.0 | Major release introducing incompatible changes |

## Changelog Categories

Future releases may use the following categories:

- Added: New application functionality.
- Changed: Modifications to existing functionality.
- Improved: Performance, usability, or reliability enhancements.
- Fixed: Corrections to identified defects.
- Deprecated: Features planned for future removal.
- Removed: Functionality removed from the application.
- Security: Security-related improvements or corrections.

---

## Repository Scope

This public repository serves as a technical portfolio showcase.

The complete operational application, institutional source data, internal security procedures, and application distribution packages are maintained separately.

---

[Return to Project Overview](README.md) | [View Development Roadmap](ROADMAP.md) | [Explore Application Features](docs/FEATURES.md)

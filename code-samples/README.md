# Code Samples

[Back to Project Overview](../README.md) | [System Architecture](../docs/ARCHITECTURE.md)

## Overview

This directory contains standalone Python examples demonstrating the core engineering concepts behind the PeopleSoft Security Audit desktop application.

These examples highlight practical software development, algorithm design, database architecture, performance optimization, automated testing, and identity and access management (IAM) principles.

All examples use fictional or synthetic data and are independent of the operational application.

## Technical Skills Demonstrated

- Python software development
- Object-oriented programming
- Algorithm design and optimization
- Mathematical set operations
- Bounded beam search
- Bitmask encoding and bitwise operations
- Memoization and caching
- Relational database design
- SQLite transaction management
- Data versioning and historical evidence preservation
- Automated regression testing with pytest
- Role-based access control (RBAC) analysis
- Security audit and access governance principles

## Code Sample Directory

| File | Purpose |
| --- | --- |
| [role_comparison.py](role_comparison.py) | Role comparison and access discrepancy classification |
| [role_discovery.py](role_discovery.py) | Intelligent role setup discovery using bounded beam search |
| [performance_optimization.py](performance_optimization.py) | Bitmask operations, caching, and performance benchmarking |
| [database_example.py](database_example.py) | SQLite persistence, versioned snapshots, and audit evidence |
| [test_role_comparison.py](test_role_comparison.py) | Automated regression testing |
| [requirements.txt](requirements.txt) | Dependencies for running the automated tests |

---

## 1. Role Comparison Engine

**File:** [role_comparison.py](role_comparison.py)

Demonstrates the foundational comparison logic used to evaluate existing role assignments against selected role setups.

### Key Concepts

- Set intersection and difference
- Consolidation of overlapping role setups
- Duplicate role elimination
- Immutable comparison results
- Exact-match detection
- Input validation

### Comparison Workflow

```mermaid
flowchart TD
    A[Actual User Roles] --> C[Role Comparison Engine]
    B[Selected Role Setups] --> D[Consolidate Unique Roles]
    D --> C
    C --> E[Matched Roles]
    C --> F[Missing Roles]
    C --> G[Additional Roles]
    E --> H[Comparison Results]
    F --> H
    G --> H
```

### Role Classification

| Classification | Definition |
| --- | --- |
| Matched | Roles present in both actual and expected assignments |
| Missing | Expected roles absent from actual assignments |
| Additional | Actual roles outside the selected role setups |
| Exact Match | No missing or additional roles |

An exact match indicates technical alignment with the selected role setups. It does not independently establish access authorization.

### Run the Example

```bash
python role_comparison.py
```

---

## 2. Intelligent Role Discovery

**File:** [role_discovery.py](role_discovery.py)

Demonstrates how existing role assignments can be analyzed to identify potential combinations of role setups.

Unlike targeted comparison, discovery evaluates candidate combinations without requiring the reviewer to select the expected setups in advance.

### Key Concepts

- Bounded beam search
- Candidate generation and ranking
- Configurable search limits
- Unique role contribution
- Cached role consolidation
- Deterministic candidate ordering
- Ambiguity detection

### Discovery Workflow

```mermaid
flowchart TD
    A[Actual Role Assignments] --> B[Identify Eligible Role Setups]
    B --> C[Evaluate Individual Candidates]
    C --> D[Generate Candidate Combinations]
    D --> E[Rank Candidates]
    E --> F{Continue Search?}
    F -->|Yes| G[Retain Best Candidates]
    G --> D
    F -->|No| H[Select Best Discovered Group]
    H --> I{Equally Ranked Alternatives?}
    I -->|Yes| J[Flag Ambiguous Recommendation]
    I -->|No| K[Return Suggested Group]
```

### Example Scenario

Actual role assignments:

- VIEW
- EDIT
- EXPORT

Available role setups:

| Role Setup | Assigned Roles |
| --- | --- |
| READER | VIEW |
| EDITOR | VIEW, EDIT |
| REPORTER | VIEW, EXPORT |
| ADMIN | VIEW, EDIT, DELETE, CONFIGURE |

Expected discovered combination:

**EDITOR + REPORTER**

| Comparison | Expected Result |
| --- | ---: |
| Matched roles | 3 |
| Missing roles | 0 |
| Additional roles | 0 |

The shared VIEW role is counted only once.

### Design Considerations

Bounded beam search limits the number of candidate groups retained for further expansion. This provides a practical balance between search complexity and computational efficiency.

Because the search is bounded, it does not guarantee that every possible combination will be evaluated.

Discovery recommendations require independent authorization review.

### Run the Example

```bash
python role_discovery.py
```

---

## 3. Performance Optimization

**File:** [performance_optimization.py](performance_optimization.py)

Demonstrates optimization techniques used to reduce repeated role comparison calculations.

### Key Concepts

- Integer bitmask encoding
- Bitwise intersection and difference
- Efficient population counting
- Least recently used (LRU) caching
- Reuse of equivalent role profiles
- Reproducible synthetic benchmarks
- Baseline and optimized result equivalence

### Optimization Workflow

```mermaid
flowchart TD
    A[Synthetic Role Assignments] --> B[Baseline Set Comparison]
    A --> C[Encode Roles as Bitmasks]
    C --> D[Reuse Encoded Profiles]
    D --> E[Cached Bitwise Comparison]
    B --> F[Baseline Results]
    E --> G[Optimized Results]
    F --> H[Verify Result Equivalence]
    G --> H
    H --> I[Report Performance Metrics]
```

### Synthetic Benchmark Configuration

| Metric | Value |
| --- | ---: |
| Fictional users | 1,000 |
| Role setups | 40 |
| Generated role profiles | 40 |
| Available roles | 120 |
| Comparisons per implementation | 40,000 |

### Benchmark Output

The script reports:

- Baseline execution time
- Optimized execution time
- Relative speedup
- Percentage change in execution time
- Cache hits and misses
- Comparison result equivalence

The benchmark verifies that all optimized comparison results are identical to the baseline results.

Execution times vary depending on hardware, runtime conditions, and workload characteristics.

This synthetic benchmark is separate from the performance measurements recorded during development of the full desktop application.

### Run the Example

```bash
python performance_optimization.py
```

---

## 4. SQLite Database Architecture

**File:** [database_example.py](database_example.py)

Demonstrates the architectural principles used to preserve historical audit evidence while allowing newer source data to be imported.

The example uses an isolated, in-memory SQLite database.

### Key Concepts

- Relational database design
- Versioned source snapshots
- Active source references
- Primary and foreign keys
- Referential integrity
- Transaction management
- Parameterized SQL queries
- Database indexes
- Historical audit evidence
- Explicit authorization confirmation

### Database Relationships

```mermaid
erDiagram
    SOURCE_SNAPSHOTS ||--o{ SNAPSHOT_ROLES : contains
    SOURCE_SNAPSHOTS ||--o| ACTIVE_SOURCES : referenced_by
    SOURCE_SNAPSHOTS ||--o{ AUDIT_RECORDS : assignment_source
    SOURCE_SNAPSHOTS ||--o{ AUDIT_RECORDS : setup_source
    AUDIT_RECORDS ||--o{ AUDIT_ROLE_EVIDENCE : contains
```

### Historical Evidence Preservation

```mermaid
flowchart TD
    A[Original Source Import] --> B[Original Snapshot]
    B --> C[Saved Audit Evidence]
    D[New Source Import] --> E[New Snapshot]
    E --> F[Updated Active Source Reference]
    B --> G[Retained Historical Source Data]
    C --> H[Historical Audit Record]
    G --> H
    F --> I[Future Audit Comparisons]
```

New imports create new source versions rather than replacing the original snapshot.

Saved audit records retain references to the source versions used during their creation.

### Database Validation

The demonstration includes checks for:

- Historical evidence preservation
- Retention of original source snapshots
- Explicit review confirmation
- SQLite database integrity
- Foreign key consistency

The database is temporary and is discarded when the demonstration ends.

### Run the Example

```bash
python database_example.py
```

---

## 5. Automated Regression Testing

**File:** [test_role_comparison.py](test_role_comparison.py)

Demonstrates automated testing of the standalone role comparison engine using pytest.

### Test Coverage

| Test Scenario | Purpose |
| --- | --- |
| Exact role match | Validate complete role alignment |
| Missing roles | Identify absent expected roles |
| Additional roles | Identify unexpected assignments |
| Overlapping role setups | Prevent duplicate role counting |
| Duplicate actual roles | Prevent inflated assignment counts |
| Duplicate selected setups | Prevent inflated expected counts |
| No matching roles | Validate unrelated assignments |
| Empty actual roles | Handle empty role collections |
| Empty setup selection | Validate required input |
| Immutable results | Prevent result field reassignment |
| Input preservation | Prevent unintended input modification |
| Role count integrity | Reconcile classification totals |
| Authorization separation | Distinguish comparison from approval |

**Total standalone test cases: 13**

These tests are independent of the full application's regression test suite.

### Run the Tests

```bash
python -m pytest -v
```

---

## Getting Started

### Requirements

- Python 3.11 recommended
- pytest for automated testing
- Windows, macOS, or a compatible Linux environment

The demonstration scripts use Python's standard library and do not require the full desktop application's dependencies.

### Clone the Repository

```bash
git clone https://github.com/dianamariahj/peoplesoft-security-audit-application.git
cd peoplesoft-security-audit-application/code-samples
```

Alternatively, download the repository as a ZIP archive, extract it, and navigate to the `code-samples` directory.

### Create a Virtual Environment

#### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install Testing Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run All Demonstrations

```bash
python role_comparison.py
python role_discovery.py
python performance_optimization.py
python database_example.py
```

### Execute Automated Tests

```bash
python -m pytest -v
```

---

## Relationship to the Desktop Application

| Portfolio Example | Application Capability |
| --- | --- |
| Role comparison | Targeted Audit |
| Role discovery | Batch Audit |
| Performance optimization | Batch Audit processing efficiency |
| Database architecture | Data Import and Audit Reports |
| Automated regression testing | Application quality assurance |

The examples illustrate selected engineering techniques rather than reproduce the complete production implementation.

## Security and Privacy

- All examples use fictional or synthetic role assignments.
- No operational database connection is required.
- No institutional credentials or employee information are included.
- No direct connection to PeopleSoft is established.
- No access provisioning or permission modification is performed.
- Technical role alignment does not establish authorization.
- Discovery recommendations require independent human review.

## Portfolio Scope

This directory is provided for technical demonstration and portfolio review.

The complete operational application, institutional data, internal configuration, and organization-specific security procedures are outside the scope of this public repository.

---

[Return to Project Overview](../README.md) | [View Application Screenshots](../screenshots/README.md) | [Explore System Architecture](../docs/ARCHITECTURE.md)

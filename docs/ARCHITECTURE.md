# Software Architecture

PeopleSoft Security Audit v1.0.0

## Architecture Overview

PeopleSoft Security Audit is a modular, local-first desktop application designed to support enterprise access reviews, role-based access validation, and security recertification.

The architecture separates user interface components, business logic, data persistence, and reporting to improve maintainability, reliability, and extensibility.

## High-Level Architecture

```mermaid
flowchart TD
    A[PySide6 Desktop Interface] --> B[Application Services]

    B --> C[Data Import and Validation]
    B --> D[Targeted Audit Engine]
    B --> E[Batch Discovery Engine]
    B --> F[Audit History Management]
    B --> G[Backup and Restore]

    C --> H[(SQLite Database)]
    D --> H
    E --> H
    F --> H
    G --> H

    F --> I[Excel Reporting]
    J[Excel and CSV Sources] --> C
    I --> K[Audit Evidence Workbook]
```

## Architectural Layers

| Layer | Technology | Responsibility |
|---|---|---|
| Presentation | PySide6 | Desktop interface and user interaction |
| Application Logic | Python | Workflow coordination and application services |
| Audit Processing | Python | Role comparison and discovery algorithms |
| Data Processing | pandas and openpyxl | Source file processing and validation |
| Persistence | SQLite | Imported snapshots and historical audit evidence |
| Reporting | openpyxl | Structured Excel report generation |
| Testing | pytest | Automated functional and regression testing |
| Distribution | PyInstaller | Standalone desktop application packaging |

## Application Modules

### Dashboard

Provides centralized visibility into imported data, source availability, and application readiness.

### Data Import

Processes Excel and CSV source files, validates incoming data, and maintains versioned import snapshots.

### Batch Audit

Analyzes user role assignments to identify potential role setup combinations using optimized comparison and discovery algorithms.

### Targeted Audit

Compares assigned roles against explicitly selected role setups using set-based operations.

### Audit Reports

Manages historical audit evidence, review statuses, record selection, and Excel exports.

### Settings

Provides local database backup and restore capabilities.

## Source Code Organization

The application follows a modular project structure.

```text
application/
├── main.py
├── core/
│   ├── database.py
│   ├── importers.py
│   ├── validators.py
│   ├── audit_engine.py
│   ├── batch_audit.py
│   ├── audit_history.py
│   ├── audit_export.py
│   └── database_backup.py
├── ui/
│   ├── dashboard.py
│   ├── data_import.py
│   ├── batch_audit.py
│   ├── targeted_audit.py
│   ├── audit_reports.py
│   └── settings.py
├── assets/
├── tests/
└── requirements.txt
```

This structure represents the application design. The operational source code is not distributed through this portfolio repository.

## Data Architecture

The persistence layer uses SQLite to maintain imported source snapshots and historical audit evidence.

```mermaid
flowchart LR
    A[Source Files] --> B[Validation]
    B --> C[Versioned Snapshots]
    C --> D[Active Source References]
    D --> E[Audit Processing]
    E --> F[Saved Audit Evidence]
    F --> G[Review Management]
    F --> H[Excel Export]
```

### Data Management Principles

- Versioned source imports
- Independent active source references
- Preservation of historical audit evidence
- Relational data integrity
- Duplicate audit detection
- Transaction-based database operations
- Local database backup and recovery

Historical audit records remain associated with the source data used during the original comparison. Subsequent imports do not automatically overwrite previously saved audit evidence.

## Role Comparison Architecture

The targeted comparison engine uses mathematical set operations to classify role assignments.

| Classification | Operation |
|---|---|
| Matched Roles | Actual intersection Expected |
| Missing Roles | Expected difference Actual |
| Additional Roles | Actual difference Expected |

Overlapping roles across multiple selected role setups are consolidated before calculating comparison results.

## Performance Architecture

The batch discovery engine incorporates several optimization techniques:

- Memoization and result caching
- Reuse of equivalent role assignment calculations
- Bitmask-based set operations
- Bounded candidate combination evaluation
- Background processing
- Progress reporting

These techniques reduce redundant computation while maintaining consistent discovery results on the validated benchmark dataset.

## Security and Data Integrity

The application is designed as a local, offline audit support tool.

- No direct connection to the PeopleSoft production environment
- No automated role provisioning or removal
- No automatic access authorization
- Explicit review confirmation
- Historical audit evidence preservation
- Source validation before processing
- Local data storage
- Database backup and restore controls

The application supports security review decisions but does not replace organizational access approval procedures.

Local database files and backups must be protected through appropriate operating system and organizational security controls.

## Design Decisions

| Decision | Rationale |
|---|---|
| Desktop application | Supports local processing without requiring hosted infrastructure |
| SQLite | Lightweight relational persistence with minimal deployment overhead |
| Modular Python architecture | Improves maintainability and testability |
| PySide6 | Supports a consistent cross-platform desktop interface |
| Versioned snapshots | Preserves historical audit context |
| Set-based comparison | Prevents duplicate role counting |
| Background processing | Maintains interface responsiveness during batch discovery |
| Explicit review confirmation | Preserves human accountability for authorization decisions |

## Extensibility

The modular architecture supports future enhancements, including:

- Centralized role setup reference documentation
- Enhanced reporting capabilities
- Additional audit analytics
- Expanded validation rules
- Further performance improvements

## Repository Scope

This document provides a portfolio-level overview of the implemented architecture. Institutional configurations, operational data, proprietary source code, and sensitive security procedures are excluded.

---

[Return to Project Overview](../README.md)

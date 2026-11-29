
# PeopleSoft Security Audit Application

![Version](https://img.shields.io/badge/Version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.11-3776AB)
![PySide6](https://img.shields.io/badge/PySide6-6.5.2-41CD52)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Tests](https://img.shields.io/badge/Tests-67%20Passed-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-lightgrey)

## Project Overview

PeopleSoft Security Audit is a cross-platform desktop application designed to streamline PeopleSoft security access reviews, role validation, and periodic access recertification.

The application centralizes role discovery, access comparison, audit evidence, reporting, and database management into a single desktop workspace.

Developed to address real-world challenges in enterprise application security administration, the solution emphasizes accuracy, operational efficiency, data integrity, and maintainability.

## Business Problem

Traditional access recertification processes can require administrators to manually compare large datasets, identify overlapping role assignments, and maintain audit evidence across multiple spreadsheets and resources.

Key challenges included:

- Identifying users with multiple role setups.
- Accurately comparing overlapping security roles.
- Detecting missing and additional role assignments.
- Reducing repetitive manual analysis.
- Maintaining historical audit evidence.
- Improving consistency across access review cycles.
- Reducing the time required to complete security reviews.

## Solution

A centralized desktop application that automates role comparison and discovery while preserving administrator oversight and authorization verification.

The application analyzes imported security data, identifies potential role setups, compares expected and actual access, and maintains historical audit records.

Role discovery recommendations support administrative decision-making but do not independently establish access authorization.

## Core Features

### Dashboard

- Centralized application overview.
- Imported user and role assignment statistics.
- Role setup inventory.
- Data source status and import timestamps.

### Data Import

- Excel-based user and role assignment imports.
- CSV-based role setup imports.
- Data validation and normalization.
- Independent data source management.
- Historical import snapshot preservation.

### Batch Audit

- Automated analysis of imported user populations.
- Intelligent discovery of potential role setup combinations.
- Deduplication of overlapping role assignments.
- Identification of matched, missing, and additional roles.
- Background processing with real-time progress tracking.
- Explicit administrator review confirmation.

### Targeted Audit

- Searchable user selection.
- Multiple role setup comparisons.
- Detailed role-level evidence.
- Automatic audit record saving.
- Duplicate audit prevention.
- Persistent review notes and status tracking.

### Audit Reports

- Centralized historical audit records.
- Batch and Targeted Audit classification.
- Search and filtering capabilities.
- Individual and bulk review actions.
- Audit record management.
- Structured Excel exports with summary and detailed evidence.

### Database Management

- Local SQLite database.
- Historical data preservation.
- Database backup and restoration.
- Backup compatibility validation.
- Automatic safety backup before restoration.

## Application Architecture

The application uses a modular architecture that separates presentation, business logic, data management, and automated testing.

```mermaid
flowchart TD
    A[Desktop User Interface - PySide6] --> B[Application Services]
    B --> C[Data Import and Validation]
    B --> D[Audit Comparison Engine]
    B --> E[Batch Discovery Engine]
    B --> F[Audit History and Reporting]
    B --> G[Backup and Restore]
    C --> H[(SQLite Database)]
    D --> H
    E --> H
    F --> H
    G --> H
    F --> I[Excel Reports]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| PySide6 | Cross-platform desktop interface |
| SQLite | Local database and audit persistence |
| openpyxl | Excel import and reporting |
| pytest | Automated regression testing |
| PyInstaller | Standalone desktop packaging |
| GitHub | Project documentation and portfolio |

## Performance Optimization

The batch discovery engine was optimized to reduce repetitive calculations while preserving the original discovery results.

Optimization techniques included:

- Memoization of repeated calculations.
- Reuse of equivalent role assignment analyses.
- Bitmask-based role comparison.
- Background processing for interface responsiveness.

### Benchmark Results

| Metric | Original | Optimized |
|---|---:|---:|
| Users analyzed | 796 | 796 |
| Processing time | 36.99 seconds | 2.67 seconds |
| Discovery results | Baseline | Identical |

### Measurable Improvements

- **92.77% reduction in processing time**
- **13.84x processing speed improvement**
- **100% result equivalence across the benchmark dataset**

The original and optimized engines were compared using the same data snapshots. Complete discovery results were verified as identical for the evaluated dataset.

## Testing and Quality Assurance

The application includes 67 automated regression tests covering:

- Data imports and validation.
- Role comparison accuracy.
- Overlapping role deduplication.
- Multi-setup role discovery.
- Historical snapshot preservation.
- Audit record persistence.
- Duplicate prevention.
- Review confirmation and bulk actions.
- Excel reporting.
- Database backup and restoration.

| Platform | Tests Passed | Failed | Execution Time |
|---|---:|---:|---:|
| macOS | 67/67 | 0 | 3.03 seconds |
| Windows | 67/67 | 0 | 7.24 seconds |

Manual functionality testing and packaged application launch testing were also completed on both operating systems.

## Cross-Platform Deployment

The application was packaged for:

| Platform | Architecture | Distribution |
|---|---|---|
| macOS | Intel x86_64 | Application bundle and DMG |
| Windows | AMD64 / x64 | Portable ZIP |

Packaged applications bundle their required Python runtime and application dependencies.

The Windows portable application was also successfully launched on a second Windows computer.

Apple Silicon compatibility has not been validated. Formal application signing and organizational distribution approval remain separate release considerations.

## Security and Data Integrity

Security-conscious design considerations include:

- Local data processing.
- Explicit authorization review confirmation.
- Historical import snapshots.
- Preservation of saved audit evidence.
- Transaction-based database operations.
- Duplicate audit record prevention.
- Backup and restoration safeguards.
- Separation of application files from operational data.

The application supports security administration and audit activities. It does not automatically grant, revoke, or modify PeopleSoft access.

## Application Interface

The desktop interface was designed around a consistent charcoal and gold visual theme, with a centralized navigation sidebar and dedicated workspaces for each major function.

Sanitized application screenshots will be added to this repository.

## Documentation

The project includes internal documentation covering:

- User Guide.
- Technical Design and Maintenance Guide.
- Release Notes.
- Testing and Validation Report.
- Distribution integrity checksums.

Public-safe technical summaries will be maintained in this repository.

## Future Development

### Planned Version 1.1.0

Role Setup Reference:

- Centralized role configuration references.
- Searchable role setup procedures.
- Step-by-step account configuration guidance.
- Associated PeopleSoft role requirements.
- Reference document management.
- Integration with existing audit workflows.

The planned enhancement will further consolidate security administration resources into a single desktop application.

## Professional Skills Demonstrated

- Enterprise application administration.
- Identity and access management.
- Security audit and recertification.
- Python software development.
- Desktop application engineering.
- Relational database design.
- Business process automation.
- Algorithm and performance optimization.
- Automated software testing.
- Cross-platform application packaging.
- Technical documentation.
- Software release management.

## Project Status

**Version 1.0.0 - Development and Packaging Complete**

The initial application release has completed automated regression testing, manual functionality testing, and cross-platform packaging.

Future enhancements will follow an incremental development and validation approach.

## Repository Scope

This repository serves as a professional project showcase.

Institutional source code, operational security data, employee information, internal configuration procedures, and application distribution packages are not included.

## Author

Developed by an Application Administrator with a focus on enterprise application security, access management, IT operations, and process automation.

# PeopleSoft Security Audit Application

![Version](https://img.shields.io/badge/Version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.11-3776AB)
![PySide6](https://img.shields.io/badge/PySide6-6.5.2-41CD52)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Tests](https://img.shields.io/badge/Application%20Tests-67%20Passed-brightgreen)
![Portfolio Tests](https://img.shields.io/badge/Portfolio%20Tests-13%20Passed-brightgreen)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-lightgrey)
![Performance](https://img.shields.io/badge/Performance-13.84x%20Speedup-orange)

## Project Overview

PeopleSoft Security Audit is a cross-platform desktop application designed to streamline PeopleSoft security access reviews, role validation, and periodic access recertification.

The application centralizes role discovery, access comparison, audit evidence, reporting, and database management into a single desktop workspace.

Developed to address real-world challenges in enterprise application security administration, the solution emphasizes accuracy, operational efficiency, data integrity, and maintainability.

## Project Highlights

| Metric | Achievement |
|---|---:|
| Application modules | 6 |
| Full application performance improvement | 13.84x |
| Full application processing time reduction | 92.78% |
| Users analyzed in application benchmark | 796 |
| Role assignments in application benchmark | 13,650 |
| Full application regression tests | 67 passed on each platform |
| Standalone portfolio regression tests | 13 passed |
| Standalone benchmark comparisons | 40,000 |
| Validated application platforms | macOS Intel and Windows x64 |

## Explore the Project

This repository provides a comprehensive technical showcase of the application's development, architecture, engineering techniques, and validated capabilities.

| Resource | Description |
|---|---|
| [Application Screenshots](screenshots/README.md) | Explore the desktop interface and primary application workspaces. |
| [Application Features](docs/FEATURES.md) | Detailed overview of all six application modules and their workflows. |
| [System Architecture](docs/ARCHITECTURE.md) | Application design, backend architecture, database structure, and engineering decisions. |
| [Performance Benchmarks](benchmarks/README.md) | Optimization techniques, benchmark methodology, and verified performance results. |
| [Testing and Validation](docs/TESTING.md) | Automated regression testing, manual validation, and cross-platform quality assurance. |
| [Deployment and Release Engineering](docs/DEPLOYMENT.md) | Application packaging, dependency management, and distribution strategy. |
| [Executable Code Samples](code-samples/README.md) | Standalone Python demonstrations and automated tests using synthetic data. |
| [Changelog](CHANGELOG.md) | Application release history and versioning strategy. |
| [Development Roadmap](ROADMAP.md) | Planned enhancements and future development direction. |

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
- Bounded candidate search and ranking.
- Deduplication of overlapping role assignments.
- Identification of matched, missing, and additional roles.
- Ambiguous candidate detection.
- Background processing with real-time progress tracking.
- Explicit administrator review confirmation.

### Targeted Audit

- Searchable user selection.
- Multiple role setup comparisons.
- Detailed role-level evidence.
- Automatic audit record saving.
- Equivalent audit record reuse.
- Persistent review notes and status tracking.

### Audit Reports

- Centralized historical audit records.
- Batch and Targeted Audit classification.
- Search and filtering capabilities.
- Individual and bulk review actions.
- Audit record management.
- Structured Excel exports with summary and detailed evidence.

### Settings and Database Management

- Local SQLite database.
- Historical data preservation.
- Database backup and restoration.
- Backup compatibility validation.
- Automatic safety backup before restoration.

For detailed functionality and workflow diagrams, see [Application Features](docs/FEATURES.md).

## Application Interface

The desktop interface was designed around a consistent charcoal and gold visual theme, with a centralized navigation sidebar and dedicated workspaces for each major function.

Sanitized application screenshots are available in the dedicated screenshot gallery.

| Application Workspace | Screenshot |
|---|---|
| Dashboard | [View Dashboard](screenshots/dashboard.png) |
| Batch Audit | [View Batch Audit](screenshots/batch.png) |
| Targeted Audit | [View Targeted Audit](screenshots/targeted.png) |
| Audit Reports | [View Audit Reports](screenshots/reports.png) |

[Explore the Application Screenshot Gallery](screenshots/README.md)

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

### Architectural Design Principles

- Separation of presentation and business logic.
- Modular and maintainable application components.
- Local relational database persistence.
- Versioned source data snapshots.
- Historical audit evidence preservation.
- Transaction-based database operations.
- Performance-conscious algorithm design.
- Separation of technical comparison from authorization decisions.

[Explore the Complete System Architecture](docs/ARCHITECTURE.md)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| PySide6 | Cross-platform desktop interface |
| SQLite | Local database and audit persistence |
| pandas | Structured data processing |
| openpyxl | Excel import and reporting |
| pytest | Automated regression testing |
| PyInstaller | Standalone desktop packaging |
| Git and GitHub | Portfolio version control and project documentation |

## Performance Optimization

The batch discovery engine was optimized to reduce repetitive calculations while preserving the original discovery results.

Optimization techniques included:

- Memoization of repeated calculations.
- Reuse of equivalent role assignment analyses.
- Integer bitmask-based role comparison.
- Cached role setup combinations.
- Cached candidate evaluations.
- Bounded candidate search.
- Background processing for interface responsiveness.

### Full Application Benchmark

| Metric | Original | Optimized |
|---|---:|---:|
| Users analyzed | 796 | 796 |
| Role setups | 42 | 42 |
| Role assignments | 13,650 | 13,650 |
| Processing time | 36.99 seconds | 2.67 seconds |
| Discovery results | Baseline | Identical |

```mermaid
xychart-beta
    title "Batch Audit Performance"
    x-axis ["Original", "Optimized"]
    y-axis "Processing Time (seconds)" 0 --> 40
    bar [36.99, 2.67]
```

### Measurable Improvements

- **92.78% reduction in processing time**
- **13.84x processing speedup**
- **Complete result equivalence across the benchmark dataset**

The original and optimized engines were compared using the same data snapshots. Complete discovery results were verified as identical for the evaluated dataset.

### Standalone Portfolio Benchmark

A separate, reproducible benchmark is included in this repository to demonstrate selected optimization techniques using synthetic data.

| Metric | Result |
|---|---:|
| Synthetic users | 1,000 |
| Unique user profiles | 40 |
| Available role setups | 40 |
| Available roles | 120 |
| Comparisons per implementation | 40,000 |
| Baseline execution time | 0.094505 seconds |
| Optimized execution time | 0.007626 seconds |
| Relative speedup | 12.39x |
| Execution time reduction | 91.93% |
| Cache hit rate | 96% |
| Comparison result equivalence | Verified |

The full application benchmark and standalone portfolio benchmark represent different workloads. Their execution times should not be directly compared.

Reported measurements represent observed benchmark runs rather than statistical averages across repeated trials.

[Explore Benchmark Methodology and Results](benchmarks/README.md)

## Executable Code Samples

The public repository includes independently executable Python examples demonstrating selected engineering techniques used throughout application development.

All examples use fictional or synthetic data and operate independently of the complete desktop application.

| Code Sample | Technical Focus |
|---|---|
| [role_comparison.py](code-samples/role_comparison.py) | Set operations, overlapping role consolidation, and comparison evidence. |
| [role_discovery.py](code-samples/role_discovery.py) | Bounded beam search, candidate ranking, and ambiguity detection. |
| [performance_optimization.py](code-samples/performance_optimization.py) | Integer bitmasks, memoization, caching, and performance benchmarking. |
| [database_example.py](code-samples/database_example.py) | SQLite relational architecture, source snapshots, and historical evidence preservation. |
| [test_role_comparison.py](code-samples/test_role_comparison.py) | Automated regression testing and comparison integrity. |

### Quick Start

Python 3.11 is recommended.

Clone the repository:

```bash
git clone https://github.com/dianamariahj/peoplesoft-security-audit-application.git
cd peoplesoft-security-audit-application/code-samples
```

Create an isolated Python environment:

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell, activate the environment using:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows users can also create the environment using the Python launcher:

```powershell
py -3.11 -m venv .venv
```

Install the standalone test dependencies:

```bash
python -m pip install -r requirements.txt
```

Execute the demonstrations:

```bash
python role_comparison.py
python role_discovery.py
python performance_optimization.py
python database_example.py
```

Execute the automated tests:

```bash
python -m pytest -v
```

The standalone examples do not require PeopleSoft connectivity, institutional source files, PySide6, or the operational application database.

[View Complete Code Sample Documentation](code-samples/README.md)

## Testing and Quality Assurance

The full application includes 67 automated regression tests covering:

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

### Full Application Regression Results

| Platform | Tests Passed | Failed | Execution Time |
|---|---:|---:|---:|
| macOS Intel | 67/67 | 0 | 3.03 seconds |
| Windows x64 | 67/67 | 0 | 7.24 seconds |

Manual functionality testing and packaged application launch testing were also completed on both operating systems.

### Standalone Portfolio Validation

The public repository was cloned into a separate local environment and validated independently of the operational application.

| Validation | Result |
|---|---|
| Role comparison demonstration | Successfully executed |
| Role discovery demonstration | Successfully executed |
| Performance optimization demonstration | Successfully executed |
| SQLite database demonstration | Successfully executed |
| Automated regression tests | 13/13 passed |
| Test execution time | 0.04 seconds |
| Performance result equivalence | Verified |
| Historical evidence preservation | Verified |
| SQLite integrity validation | Passed |
| Foreign key validation | Passed |

Standalone validation was completed on macOS using Python 3.11.7 and pytest 9.2.0.

The standalone examples have not been independently validated on Windows or Linux.

The full application and standalone portfolio maintain separate automated test suites.

[Explore Testing and Validation Documentation](docs/TESTING.md)

## Cross-Platform Deployment

The application was packaged for:

| Platform | Architecture | Distribution |
|---|---|---|
| macOS | Intel x86_64 | Application bundle and DMG |
| Windows | AMD64 / x64 | Portable ZIP |

Packaged applications bundle their required Python runtime and application dependencies.

The Windows portable application was also successfully launched on a second Windows computer.

### Deployment Highlights

- Shared cross-platform application codebase.
- Isolated development environments.
- Recorded application dependency versions.
- Platform-specific application packaging.
- Custom application icons.
- Separation of application binaries from operational data.
- Distribution archive integrity verification.
- Cross-platform functional validation.

Native Apple Silicon and Rosetta compatibility have not been validated. The macOS application uses ad hoc signing and is not notarized. The Windows executable is not Authenticode signed.

Formal application signing and organizational distribution approval remain separate release considerations.

[Explore Deployment and Release Engineering](docs/DEPLOYMENT.md)

## Security and Data Integrity

Security-conscious design considerations include:

- Local data processing.
- Explicit authorization review confirmation.
- Historical import snapshots.
- Preservation of saved audit evidence.
- Parameterized database queries.
- Relational database integrity constraints.
- Transaction-based database operations.
- Equivalent audit record reuse.
- Backup and restoration safeguards.
- Separation of application files from operational data.

### Authorization Boundaries

The application supports security administration and audit activities.

It does not:

- Automatically grant PeopleSoft access.
- Revoke PeopleSoft access.
- Modify PeopleSoft role assignments.
- Provision user accounts.
- Automatically approve access requests.
- Replace established organizational authorization processes.

An exact technical role match does not independently establish that access is authorized.

Local database files and backups are not encrypted by the application. A comprehensive independent security assessment has not been performed.

## Documentation

### Public Technical Documentation

| Document | Description |
|---|---|
| [Application Features](docs/FEATURES.md) | Functional capabilities and application workflows. |
| [System Architecture](docs/ARCHITECTURE.md) | Technical architecture and design decisions. |
| [Testing and Validation](docs/TESTING.md) | Automated and manual quality assurance results. |
| [Deployment and Release Engineering](docs/DEPLOYMENT.md) | Packaging and distribution strategy. |
| [Performance Benchmarks](benchmarks/README.md) | Performance measurements and optimization analysis. |
| [Code Samples](code-samples/README.md) | Executable demonstrations and reproduction instructions. |
| [Screenshot Gallery](screenshots/README.md) | Sanitized application interface screenshots. |
| [Changelog](CHANGELOG.md) | Application version history. |
| [Development Roadmap](ROADMAP.md) | Planned enhancements and future development opportunities. |

### Operational Documentation

The project also includes separately maintained operational documentation covering:

- Application User Guide.
- Technical Design and Maintenance Guide.
- Release Notes.
- Testing and Validation Report.
- Release integrity and checksum records.

Operational documentation and application distribution packages are not included in the public repository.

## Repository Structure

```text
peoplesoft-security-audit-application/
|
|-- README.md
|-- CHANGELOG.md
|-- ROADMAP.md
|
|-- benchmarks/
|   |-- README.md
|
|-- code-samples/
|   |-- README.md
|   |-- role_comparison.py
|   |-- role_discovery.py
|   |-- performance_optimization.py
|   |-- database_example.py
|   |-- test_role_comparison.py
|   |-- requirements.txt
|
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- FEATURES.md
|   |-- TESTING.md
|   |-- DEPLOYMENT.md
|
|-- screenshots/
    |-- README.md
    |-- dashboard.png
    |-- batch.png
    |-- targeted.png
    |-- reports.png
```

The repository structure illustrates the primary public portfolio resources rather than the complete operational application source tree.

## Future Development

### Planned Version 1.1.0

The next planned feature release will introduce a seventh application module: Role Setup Reference.

Proposed capabilities include:

- Centralized role configuration references.
- Searchable role setup procedures.
- Approved step-by-step configuration guidance.
- Associated PeopleSoft role requirements.
- Reference document management.
- Reference maintenance capabilities.
- Potential integration with existing audit workflows.

The planned enhancement will further consolidate security administration resources into a single desktop application.

Final implementation and storage decisions will be determined during requirements assessment and technical design.

[Explore the Development Roadmap](ROADMAP.md)

## Professional Skills Demonstrated

### Enterprise IT and Security

- Enterprise application administration.
- Identity and access management.
- Role-based access control analysis.
- Security audit and recertification.
- Access governance and authorization review.
- Operational process improvement.

### Software Engineering

- Python software development.
- Cross-platform desktop application engineering.
- Modular application architecture.
- Relational database design.
- Business process automation.
- Algorithm design and performance optimization.
- Set operations and bitwise programming.
- Memoization and caching.
- Historical data management.

### Quality Assurance and Release Engineering

- Automated software testing.
- Regression testing.
- Functional validation.
- Performance benchmarking.
- Cross-platform application packaging.
- Dependency management.
- Software release management.
- Technical documentation.
- GitHub portfolio development.

## Project Status

**Version 1.0.0 - Development and Packaging Complete**

The initial application release has completed automated regression testing, manual functionality testing, and cross-platform packaging.

| Milestone | Status |
|---|---|
| Application development | Completed |
| Performance optimization | Completed |
| Automated regression testing | Completed |
| Manual functional validation | Completed |
| macOS Intel packaging | Completed |
| Windows x64 packaging | Completed |
| Technical documentation | Completed |
| Public portfolio documentation | Completed |
| Standalone code sample validation | Completed |
| Version 1.1.0 enhancement | Planned |

Future enhancements will follow an incremental development and validation approach.

[View Application Release History](CHANGELOG.md)

## Repository Scope

This repository serves as a professional project showcase.

It provides technical documentation, sanitized application screenshots, performance benchmarks, and representative executable code samples demonstrating selected engineering techniques.

The standalone code samples are simplified demonstrations and do not represent the complete operational application.

The following are not included:

- Complete operational application source code.
- Institutional source data.
- Operational security records.
- Employee information.
- Internal configuration procedures.
- Organization-specific role definitions.
- Operational database files and backups.
- Application distribution packages.

This repository is not an official PeopleSoft product distribution.

## Author

Developed by an Application Administrator with a focus on enterprise application security, access management, IT operations, software development, and process automation.

This project demonstrates the practical integration of enterprise security administration and software engineering to address operational challenges through maintainable, performance-conscious application development.

---

[Application Screenshots](screenshots/README.md) | [Architecture](docs/ARCHITECTURE.md) | [Code Samples](code-samples/README.md) | [Benchmarks](benchmarks/README.md) | [Roadmap](ROADMAP.md)

# Deployment and Release Engineering

[Back to Project Overview](../README.md) | [System Architecture](ARCHITECTURE.md) | [Testing and Validation](TESTING.md)

## Overview

PeopleSoft Security Audit v1.0.0 was developed and packaged as a standalone, cross-platform desktop application.

The deployment strategy focused on portability, consistent application behavior, dependency management, local data persistence, and simplified distribution.

Application builds were successfully created and validated for Intel-based macOS and Windows x64 environments.

## Deployment Summary

| Component | Configuration |
| --- | --- |
| Application version | 1.0.0 |
| Programming language | Python 3.11 |
| Desktop framework | PySide6 6.5.2 |
| Database | SQLite |
| Packaging framework | PyInstaller 6.22.3 |
| macOS distribution | DMG application package |
| Windows distribution | Portable ZIP package |
| Application processing | Local desktop execution |
| Database storage | Separate from application binaries |

---

## 1. Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic and backend processing |
| PySide6 | Cross-platform graphical user interface |
| SQLite | Local relational database |
| pandas | Structured data processing |
| openpyxl | Excel ingestion and reporting |
| pytest | Automated regression testing |
| PyInstaller | Standalone application packaging |
| Git and GitHub | Public portfolio version control and documentation |

### Dependency Management

Application development and validation used isolated Python virtual environments.

Dependency versions were recorded to support consistent development and application builds.

The standalone public portfolio examples maintain a separate, minimal dependency configuration because they do not require the complete desktop application framework.

---

## 2. Deployment Architecture

The application separates executable components from persistent operational data.

```mermaid
flowchart TD
    A[Python Application Source] --> B[Application Dependencies]
    B --> C[PyInstaller Build Process]
    C --> D[macOS Application Bundle]
    C --> E[Windows Portable Application]
    D --> F[Local Application Execution]
    E --> F
    F --> G[Local SQLite Database]
    G --> H[Database Backups]
    G --> I[Excel Audit Reports]
```

### Application Components

Packaged application components include:

- Application executable.
- Python runtime components.
- Required application libraries.
- Graphical user interface resources.
- Application icons and visual assets.

### Persistent Data Components

Persistent data is maintained separately from packaged application binaries.

This includes:

- Imported source snapshots.
- Active source references.
- Historical audit records.
- Role comparison evidence.
- Reviewer notes.
- Database backups.

Separating application binaries from operational data supports maintenance and reduces the risk of replacing persistent records during application updates.

---

## 3. Build and Release Workflow

```mermaid
flowchart TD
    A[Complete Application Development] --> B[Validate Dependencies]
    B --> C[Execute Regression Tests]
    C --> D[Create Platform-Specific Build]
    D --> E[Validate Packaged Application]
    E --> F[Perform Manual Functional Testing]
    F --> G[Inspect Package Contents]
    G --> H[Create Distribution Archive]
    H --> I[Verify Archive Integrity]
    I --> J[Prepare Release Documentation]
    J --> K[Archive Release Artifacts]
```

### Release Preparation

The release preparation process included:

1. Final application functionality validation.
2. Automated regression testing.
3. Platform-specific dependency installation.
4. Standalone application packaging.
5. Packaged application execution testing.
6. Preliminary inspection of distribution contents.
7. Distribution archive creation.
8. Archive integrity verification.
9. Release documentation preparation.

---

## 4. macOS Deployment

### Build Environment

| Component | Configuration |
| --- | --- |
| Operating system | macOS Sonoma 14.8.9 |
| Processor architecture | Intel x86_64 |
| Python version | 3.11.7 |
| Desktop framework | PySide6 6.5.2 |
| Packaging framework | PyInstaller 6.22.3 |

### Application Packaging

The macOS application was packaged as a graphical application bundle using PyInstaller.

The application bundle includes the required runtime components, dependencies, interface resources, and application icon.

### Distribution Format

The application bundle was packaged into a DMG disk image for distribution.

| Artifact | Approximate Size |
| --- | ---: |
| Application bundle | 197 MiB |
| DMG distribution package | 72 MiB |

### Release Artifact

```text
PeopleSoft-Security-Audit-v1.0.0-macOS-Intel.dmg
```

### macOS Validation

Validation activities included:

- Successful application bundle creation.
- Application startup and execution.
- Desktop interface validation.
- Manual application functionality testing.
- Automated regression testing.
- Application bundle signature verification.
- DMG archive integrity verification.

### Signing and Compatibility

The macOS application uses ad hoc signing.

Developer ID signing and Apple notarization were not implemented for version 1.0.0.

The validated application build targets Intel-based macOS hardware.

Native Apple Silicon builds and execution through Rosetta have not been independently validated.

---

## 5. Windows Deployment

### Build Environment

| Component | Configuration |
| --- | --- |
| Operating system | Windows 11 Enterprise |
| Processor architecture | x64 |
| Python version | 3.11.9 |
| Desktop framework | PySide6 6.5.2 |
| Packaging framework | PyInstaller 6.22.3 |

### Application Packaging

The Windows application was packaged using PyInstaller's one-directory distribution approach.

The packaged application contains the executable and its required supporting runtime files.

### Distribution Structure

```text
PeopleSoft Security Audit/
    PeopleSoft Security Audit.exe
    _internal/
```

The executable and supporting internal directory must remain together.

### Portable Distribution Strategy

Version 1.0.0 uses a portable Windows application package rather than a traditional installation wizard.

This approach was selected to:

- Simplify application distribution.
- Reduce installation complexity.
- Avoid requiring a separate installer framework.
- Support straightforward application extraction and execution.
- Maintain a self-contained application directory.

A desktop shortcut can be created for convenient application access.

### Distribution Format

| Artifact | Approximate Size |
| --- | ---: |
| Packaged application directory | 147.66 MiB |
| Portable ZIP archive | 55.62 MiB |

### Release Artifact

```text
PeopleSoft-Security-Audit-v1.0.0-Windows-x64-Portable.zip
```

### Windows Validation

Validation activities included:

- Successful executable creation.
- Packaged application startup.
- Desktop interface validation.
- Manual application functionality testing.
- Automated regression testing.
- ZIP archive integrity verification.
- Application execution on a second Windows computer.
- Desktop shortcut functionality.

The Windows executable is not Authenticode signed.

---

## 6. Cross-Platform Engineering

A shared application codebase was used to produce the macOS and Windows application builds.

Platform-specific packaging addressed differences in executable formats, application icons, bundled resources, and distribution formats.

| Component | macOS | Windows |
| --- | --- | --- |
| Application format | Application bundle | Executable with runtime directory |
| Distribution format | DMG | ZIP |
| Application icon format | ICNS | ICO |
| Validated architecture | Intel x86_64 | x64 |
| Traditional installer | Not required | Not implemented |
| Automated regression tests | 67 passed | 67 passed |
| Manual functional validation | Passed | Passed |

### Cross-Platform Design Considerations

- Shared Python application logic.
- Consistent PySide6 desktop interface.
- Platform-compatible filesystem handling.
- Local SQLite persistence.
- Bundled application resources.
- Platform-specific application icons.
- Independent application packaging and validation.

---

## 7. Local Data Persistence

The application maintains its operational database separately from the packaged executable.

This architecture supports:

- Historical audit evidence preservation.
- Application maintenance.
- Independent database backup and recovery.
- Separation of application resources from operational records.

### Application Update Concept

```mermaid
flowchart LR
    A[Existing Application] --> C[Persistent Local Database]
    B[Updated Application] --> C
    C --> D[Historical Audit Evidence]
    C --> E[Current Source Data]
    C --> F[Reviewer Notes]
```

Future application updates must maintain database compatibility or provide appropriate migration procedures.

Database backups should be created before application upgrades that introduce database schema changes.

### Backup and Recovery

The application includes database backup and restoration functionality.

Restoration requires compatibility validation and explicit user confirmation.

A safety backup is created before replacing the active database during restoration.

Database backups are not encrypted by the application.

---

## 8. Release Artifacts

The version 1.0.0 release preparation produced the following application artifacts.

| Artifact | Purpose |
| --- | --- |
| macOS Intel DMG | macOS application distribution |
| Windows x64 Portable ZIP | Windows application distribution |
| Source Code ZIP | Development source preservation |

### Release Artifact Names

```text
PeopleSoft-Security-Audit-v1.0.0-macOS-Intel.dmg

PeopleSoft-Security-Audit-v1.0.0-Windows-x64-Portable.zip

PeopleSoft-Security-Audit-v1.0.0-Source.zip
```

Supporting release documentation includes:

- Application user guide.
- Technical design and maintenance guide.
- Release notes.
- Testing and validation report.
- Release checksum records.

These operational release artifacts are maintained separately from the public portfolio repository.

---

## 9. Package Integrity and Security Considerations

### Archive Integrity

Distribution archives were evaluated using platform-appropriate integrity verification tools.

Validation included:

- macOS DMG integrity verification.
- Windows ZIP archive integrity verification.
- macOS application bundle signature verification.

### Cryptographic Checksums

SHA-256 checksums support release artifact identification and integrity verification.

A recorded checksum can be compared against a newly calculated checksum to identify whether an artifact has changed.

Checksum verification does not independently establish software authenticity or replace trusted digital signing.

### Preliminary Package Inspection

Application distribution contents were inspected for selected operational data file extensions.

No matching operational database, spreadsheet, CSV, or backup files were identified during the preliminary package scans.

These checks are not a substitute for comprehensive security review or complete package content inspection.

### Operational Data Protection

The application and its associated operational records must be handled according to applicable organizational security and data management requirements.

The public repository does not distribute:

- Operational application binaries.
- Complete operational source code.
- Institutional datasets.
- User access records.
- Internal configuration documentation.
- Database backups.

---

## 10. Release Limitations

The following limitations apply to version 1.0.0:

- Native Apple Silicon builds have not been validated.
- Rosetta compatibility has not been independently verified.
- macOS Developer ID signing and notarization are not implemented.
- Windows Authenticode signing is not implemented.
- A traditional Windows installer is not provided.
- Automatic application updates are not implemented.
- Database files and backups are not encrypted by the application.
- A comprehensive independent security assessment has not been performed.

The public portfolio examples are independent of the packaged desktop application and can be executed using the instructions in the [Code Samples Documentation](../code-samples/README.md).

---

## 11. Engineering Outcomes

The deployment and release process demonstrates practical experience in:

- Cross-platform desktop application development.
- Python dependency management.
- Isolated development environments.
- Standalone application packaging.
- Platform-specific resource bundling.
- Portable application distribution.
- Application lifecycle management.
- Persistent data separation.
- Release artifact management.
- Archive integrity verification.
- Cross-platform quality assurance.
- Technical release documentation.

PeopleSoft Security Audit v1.0.0 demonstrates the complete progression from application requirements and software development through testing, optimization, packaging, and release preparation.

---

[Return to Project Overview](../README.md) | [Explore System Architecture](ARCHITECTURE.md) | [View Testing and Validation](TESTING.md)

# Application Features

[Back to Project Overview](../README.md) | [System Architecture](ARCHITECTURE.md) | [Application Screenshots](../screenshots/README.md)

## Overview

PeopleSoft Security Audit v1.0.0 is a cross-platform desktop application designed to streamline security access reviews, role assignment analysis, and access recertification activities.

The application combines automated comparison, intelligent role discovery, historical evidence preservation, and structured reporting within a centralized desktop interface.

## Application Modules

| Module | Primary Purpose |
| --- | --- |
| Dashboard | Application overview and source data status |
| Data Import | Source data ingestion and version management |
| Batch Audit | Automated role setup discovery across users |
| Targeted Audit | Detailed individual access comparison |
| Audit Reports | Historical evidence, review management, and reporting |
| Settings | Database backup and restoration |

---

## 1. Dashboard

The Dashboard provides a centralized overview of application readiness and imported source data.

![Application Dashboard](../screenshots/dashboard.png)

### Capabilities

- Display the number of imported users.
- Display the total number of role assignments.
- Display the number of available role setups.
- Display the most recent import information.
- Identify the availability of required source datasets.
- Provide centralized navigation to application modules.

### Benefits

- Immediate visibility into application readiness.
- Reduced uncertainty about imported source data.
- Simplified navigation between audit activities.

---

## 2. Data Import

The Data Import module manages the source datasets required for security access analysis.

### Supported Source Formats

| Source | Format |
| --- | --- |
| User and role assignment data | Microsoft Excel |
| Role setup definitions | CSV |

### Capabilities

- Import user and role assignment datasets.
- Import role setup definitions.
- Validate incoming source data.
- Normalize role and user identifiers.
- Consolidate duplicate role assignments.
- Display import results and source information.
- Maintain independent active source references.
- Clear active source references without deleting historical audit evidence.

### Source Version Management

Each successful import creates a new source snapshot.

Previous source versions remain available to support historical audit records.

```mermaid
flowchart TD
    A[Source File] --> B[Validate Data]
    B --> C{Validation Successful?}
    C -->|No| D[Report Validation Issue]
    C -->|Yes| E[Normalize Data]
    E --> F[Create Source Snapshot]
    F --> G[Update Active Source Reference]
    F --> H[Preserve Historical Versions]
```

### Benefits

- Consistent source data preparation.
- Reduced manual spreadsheet processing.
- Improved historical traceability.
- Separation of current and historical source data.

---

## 3. Batch Audit

The Batch Audit module analyzes imported user role assignments and identifies potential role setup combinations.

![Batch Audit](../screenshots/batch.png)

### Capabilities

- Analyze multiple users within a single discovery operation.
- Evaluate individual role setups.
- Evaluate potential role setup combinations.
- Identify exact and partial role alignment.
- Rank candidate role setup groups.
- Consolidate overlapping role assignments.
- Identify equally ranked candidate groups.
- Search discovery results by user identifier.
- Display detailed matched, missing, and additional roles.
- Display individual setup comparison evidence.
- Display consolidated group comparison evidence.
- Provide progress feedback during discovery.
- Perform discovery processing in a background worker.
- Save reviewed audit evidence following explicit review confirmation.

### Intelligent Role Discovery

The discovery engine uses a bounded search strategy to identify promising combinations of role setups.

Candidate evaluation considers role overlap, missing roles, additional roles, and group complexity.

Performance optimization techniques include:

- Integer bitmask operations.
- Cached candidate evaluations.
- Reusable role assignment profiles.
- Reduced redundant computation.

Additional technical details are available in the [Performance Benchmarks](../benchmarks/README.md).

### Discovery and Review Workflow

```mermaid
flowchart TD
    A[Imported User Assignments] --> B[Run Batch Discovery]
    C[Imported Role Setups] --> B
    B --> D[Evaluate Candidate Groups]
    D --> E[Display Discovery Results]
    E --> F[Reviewer Examines Evidence]
    F --> G{Authorization Independently Confirmed?}
    G -->|No| H[Continue Review]
    G -->|Yes| I[Mark Reviewed]
    I --> J[Save Historical Audit Evidence]
```

### Security Considerations

Discovery recommendations are based on technical role alignment.

They do not independently establish that a user is authorized to hold the identified roles.

Running discovery or browsing its results does not automatically create historical audit records.

### Benefits

- Reduced repetitive manual comparisons.
- Improved visibility into potential role setup combinations.
- Efficient analysis of larger user populations.
- Structured evidence for reviewer evaluation.

---

## 4. Targeted Audit

The Targeted Audit module provides detailed comparison of an individual user's existing role assignments against explicitly selected role setups.

![Targeted Audit](../screenshots/targeted.png)

### Capabilities

- Search for individual users.
- Select one or multiple role setups.
- Search available role setup definitions.
- Preserve selected setups while filtering search results.
- Consolidate unique expected roles across selected setups.
- Compare actual and expected role assignments.
- Display matched, missing, and additional roles.
- Identify exact technical role alignment.
- Automatically preserve comparison evidence with a pending review status.
- Reuse equivalent saved audit records.
- Add and update reviewer notes.
- Complete reviews through explicit authorization confirmation.

### Role Comparison Logic

| Classification | Description |
| --- | --- |
| Matched | Actual roles that are also expected |
| Missing | Expected roles absent from actual assignments |
| Additional | Actual roles outside the selected role setups |
| Exact Match | No missing or additional roles |

Shared roles across multiple selected setups are counted only once.

### Example Scenario

The following example uses fictional role assignments.

| Selected Setup | Expected Roles |
| --- | --- |
| EDITOR | VIEW, EDIT |
| REPORTER | VIEW, EXPORT |

Combined expected roles:

- VIEW
- EDIT
- EXPORT

Actual user roles:

- VIEW
- EDIT
- DELETE

Comparison results:

| Classification | Roles |
| --- | --- |
| Matched | VIEW, EDIT |
| Missing | EXPORT |
| Additional | DELETE |

The comparison identifies two matched roles, one missing role, and one additional role.

### Benefits

- Detailed individual access analysis.
- Accurate handling of overlapping role definitions.
- Consistent discrepancy classification.
- Reduced manual comparison errors.
- Structured evidence for access recertification.

---

## 5. Audit Reports

The Audit Reports module provides centralized access to saved audit evidence and review history.

![Audit Reports](../screenshots/reports.png)

### Capabilities

- Display historical audit records.
- Identify targeted and batch audit records.
- Display audit review status.
- Display matched, missing, and additional role counts.
- Search historical audit records.
- View saved reviewer notes.
- Select individual or multiple records.
- Select all displayed records.
- Complete selected reviews through explicit confirmation.
- Delete selected audit records through deliberate user action.
- Export selected historical audit evidence to Microsoft Excel.

### Review Status

| Status | Description |
| --- | --- |
| Needs Review | Saved comparison evidence awaiting review completion |
| Reviewed | Review completed following explicit authorization confirmation |

### Excel Reporting

The Excel export provides two structured worksheets.

#### Audit Summary

Contains high-level audit information, including:

- Audit identifier.
- User information.
- Audit type.
- Review status.
- Selected role setups.
- Actual and expected role counts.
- Matched, missing, and additional role counts.
- Audit date.
- Reviewer notes.

#### Role Details

Contains individual role-level comparison evidence, including:

- Audit identifier.
- User identifier.
- Role classification.
- Role name.

### Reporting Features

- Structured worksheet formatting.
- Column filtering.
- Frozen header rows.
- Formula-injection protection for exported text.
- Export of saved historical evidence rather than recalculated current assignments.

### Benefits

- Centralized audit evidence management.
- Improved historical traceability.
- Consistent reporting formats.
- Reduced manual report preparation.
- Support for access recertification documentation.

---

## 6. Settings

The Settings module provides database maintenance and recovery capabilities.

### Capabilities

- Create local database backups.
- Restore compatible database backups.
- Validate database compatibility before restoration.
- Require explicit restoration confirmation.
- Create a safety backup before replacing the active database.
- Refresh application data following successful restoration.
- Display database security and maintenance guidance.

### Backup and Recovery Workflow

```mermaid
flowchart TD
    A[Active Application Database] --> B[Create Backup]
    B --> C[Backup File]
    C --> D[Select Backup for Restoration]
    D --> E[Validate Compatibility]
    E --> F{Valid Backup?}
    F -->|No| G[Reject Restoration]
    F -->|Yes| H[Request User Confirmation]
    H --> I[Create Safety Backup]
    I --> J[Restore Selected Database]
    J --> K[Refresh Application Data]
```

### Security Considerations

Database backups may contain sensitive audit information.

Backup files are not encrypted by the application and must be stored and handled appropriately.

### Benefits

- Improved recoverability.
- Reduced risk of accidental data loss.
- Preservation of historical audit records.
- Simplified database maintenance.

---

## Cross-Module Capabilities

### Historical Evidence Preservation

Audit records retain references to the source snapshots used during their creation.

Importing newer source data does not overwrite previously saved comparison evidence.

### Duplicate Prevention

Equivalent saved audit records can be reused rather than unnecessarily duplicated.

Overlapping role assignments are consolidated before comparison.

### Independent Authorization Review

Technical role alignment and access authorization are treated as separate concepts.

A successful comparison does not automatically establish that access is approved.

Review completion requires explicit confirmation from the reviewer.

### Local Data Processing

The application processes imported source data locally.

It does not require a direct connection to the PeopleSoft environment to perform role comparisons.

### Non-Intrusive Security Analysis

The application does not:

- Provision user accounts.
- Assign PeopleSoft roles.
- Remove PeopleSoft roles.
- Modify user permissions.
- Automatically approve access requests.
- Replace established authorization processes.

### Cross-Platform Desktop Interface

The application provides a consistent desktop experience using Python and PySide6.

Application builds and functional validation were completed for:

- macOS on Intel-based hardware.
- Windows on x64 hardware.

---

## End-to-End Application Workflow

```mermaid
flowchart TD
    A[Dashboard] --> B[Import Source Data]
    B --> C{Audit Approach}
    C -->|Multiple Users| D[Batch Audit]
    C -->|Individual User| E[Targeted Audit]
    D --> F[Evaluate Discovery Evidence]
    E --> G[Evaluate Comparison Evidence]
    F --> H[Independent Authorization Review]
    G --> H
    H --> I[Historical Audit Records]
    I --> J[Audit Reports]
    J --> K[Excel Export]
    I --> L[Database Backup and Recovery]
```

---

## Feature Availability

| Feature | Version 1.0.0 |
| --- | --- |
| Centralized dashboard | Available |
| Excel and CSV source imports | Available |
| Source data validation | Available |
| Versioned source snapshots | Available |
| Batch role discovery | Available |
| Multi-setup role comparison | Available |
| Candidate ranking | Available |
| Ambiguity detection | Available |
| Individual targeted audits | Available |
| Historical audit evidence | Available |
| Equivalent audit record reuse | Available |
| Reviewer notes | Available |
| Individual and bulk review management | Available |
| Excel audit reporting | Available |
| Database backup and restoration | Available |
| macOS Intel application build | Available |
| Windows x64 portable application build | Available |

---

## Application Scope

PeopleSoft Security Audit is designed to assist reviewers with access analysis, evidence management, and security recertification activities.

It supports established security governance processes rather than replacing them.

The public portfolio repository documents application capabilities and provides representative technical examples. The complete operational application, internal security procedures, institutional datasets, and organization-specific role definitions are not distributed through this repository.

---

[Return to Project Overview](../README.md) | [View Application Screenshots](../screenshots/README.md) | [Explore System Architecture](ARCHITECTURE.md) | [Explore Code Samples](../code-samples/README.md)

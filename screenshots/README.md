# Application Interface

PeopleSoft Security Audit v1.0.0

## Overview

The application provides a centralized desktop workspace for PeopleSoft security access reviews, role discovery, access comparison, audit evidence management, and reporting.

Built with Python and PySide6, the interface is designed to provide a consistent user experience across Windows and macOS.

## Dashboard

The Dashboard provides a centralized overview of imported data, source availability, and application readiness.

![Application Dashboard](dashboard.png)

## Batch Audit

Batch Audit analyzes imported user role assignments to identify potential role setup combinations. A background processing mechanism provides progress feedback during discovery.

![Batch Audit](batch.png)

## Targeted Audit

Targeted Audit enables administrators to compare assigned roles against explicitly selected role setups, identifying matched, missing, and additional roles.

![Targeted Audit](targeted.png)

## Audit Reports

The Audit Reports interface provides centralized access to saved audit evidence, review status management, record selection, and Excel reporting capabilities.

![Audit Reports](reports.png)

## Additional Application Modules

The application also includes:

- **Data Import:** Source file validation, import management, and historical data snapshots.
- **Settings:** Local database backup and restore functionality.

## Interface Design Principles

- Consistent navigation and visual styling
- Centralized audit workflows
- Clear operational feedback
- Explicit review and confirmation controls
- Cross-platform desktop compatibility
- Separation of presentation and business logic

## Data Privacy

The screenshots presented in this repository are sanitized application captures. Sensitive operational information has been excluded. Some images are cropped to highlight specific interface functionality.

---

[Return to Project Overview](../README.md)

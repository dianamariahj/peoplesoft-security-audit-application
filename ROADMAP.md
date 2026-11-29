# Development Roadmap

[Back to Project Overview](README.md) | [Application Features](docs/FEATURES.md) | [Changelog](CHANGELOG.md)

## Overview

The PeopleSoft Security Audit development roadmap outlines the application's current capabilities, planned enhancements, and potential future development opportunities.

Future development will follow an incremental approach focused on practical functionality, maintainability, security, performance, and operational efficiency.

The application will continue to support established access governance processes without introducing automated access provisioning or unauthorized modifications to PeopleSoft.

## Current Release

| Component | Status |
| --- | --- |
| Current application version | 1.0.0 |
| Application development | Completed |
| Automated regression testing | Completed |
| Cross-platform validation | Completed |
| Application packaging | Completed |
| Technical documentation | Completed |
| Public portfolio development | Established |
| Next planned feature release | 1.1.0 |

---

## 1. Development Principles

Future development will prioritize:

- Practical solutions to operational requirements.
- Incremental and maintainable application enhancements.
- Consistent desktop interface design.
- Preservation of historical audit evidence.
- Separation of technical analysis from access authorization.
- Backward compatibility where practical.
- Local data processing.
- Performance-conscious implementation.
- Automated regression testing.
- Cross-platform compatibility.
- Clear technical and user documentation.
- Avoidance of unnecessary architectural complexity.

New functionality should provide measurable operational or usability benefits without compromising existing application capabilities.

---

## 2. Version 1.0.0 - Completed

The initial release established the application's core architecture and operational capabilities.

### Application Modules

- [x] Dashboard
- [x] Data Import
- [x] Batch Audit
- [x] Targeted Audit
- [x] Audit Reports
- [x] Settings

### Core Capabilities

- [x] Excel and CSV source imports.
- [x] Source data validation and normalization.
- [x] Versioned source snapshots.
- [x] Individual role comparison.
- [x] Multi-setup role comparison.
- [x] Intelligent batch role discovery.
- [x] Candidate ranking and ambiguity detection.
- [x] Historical audit evidence preservation.
- [x] Explicit authorization review.
- [x] Equivalent audit record reuse.
- [x] Reviewer note management.
- [x] Excel reporting.
- [x] Database backup and restoration.

### Engineering Milestones

- [x] Modular application architecture.
- [x] SQLite relational database implementation.
- [x] Integer bitmask optimization.
- [x] Memoization and reusable role assignment profiles.
- [x] Performance result equivalence validation.
- [x] Automated regression testing.
- [x] macOS Intel application packaging.
- [x] Windows x64 portable application packaging.
- [x] Cross-platform functional validation.
- [x] Technical and release documentation.

### Release Outcomes

| Metric | Result |
| --- | ---: |
| Application modules | 6 |
| Automated regression tests | 67 passed |
| Validated application platforms | 2 |
| Full application benchmark speedup | 13.84x |
| Full application execution time reduction | 92.78% |
| Standalone portfolio regression tests | 13 passed |

---

## 3. Version 1.1.0 - Planned Feature Release

### Primary Enhancement: Role Setup Reference

The next planned feature release will introduce a dedicated Role Setup Reference module.

The objective is to centralize role setup reference information and approved procedural documentation within the existing desktop application.

This enhancement will support reviewers and administrators by reducing the need to navigate multiple separate reference documents during security administration activities.

### Current Workflow Challenge

Role setup reference information may be maintained across multiple individual documents and supporting resources.

Locating the appropriate reference material can require additional manual navigation and document searches.

A centralized reference module is intended to improve accessibility, consistency, and maintenance of this information.

### Proposed Application Navigation

| Position | Application Module | Status |
| --- | --- | --- |
| 1 | Dashboard | Existing |
| 2 | Data Import | Existing |
| 3 | Batch Audit | Existing |
| 4 | Targeted Audit | Existing |
| 5 | Audit Reports | Existing |
| 6 | Role Setup Reference | Planned |
| 7 | Settings | Existing |

### Proposed Capabilities

#### Centralized Reference Library

- [ ] Establish a centralized role setup reference library.
- [ ] Organize reference information by role setup.
- [ ] Display role setup names and identifiers.
- [ ] Provide searchable reference entries.
- [ ] Display approved procedural guidance.
- [ ] Support associated documentation and reference resources.
- [ ] Support relevant instructional screenshots where appropriate.

#### Role Setup Integration

- [ ] Associate reference entries with available role setup definitions.
- [ ] Display associated roles from the imported role setup catalog.
- [ ] Evaluate navigation from Targeted Audit to relevant reference entries.
- [ ] Evaluate navigation from Batch Audit discovery results to reference entries.
- [ ] Maintain separation between reference information and audit comparison evidence.

#### Reference Maintenance

- [ ] Evaluate existing reference documentation and storage requirements.
- [ ] Define a maintainable reference data structure.
- [ ] Support controlled reference entry creation and updates.
- [ ] Display reference modification information.
- [ ] Preserve reference information during application maintenance.
- [ ] Extend backup and restoration functionality as necessary.

### Proposed Reference Workflow

```mermaid
flowchart TD
    A[Role Setup Reference Module] --> B[Search or Select Role Setup]
    B --> C[Display Reference Information]
    C --> D[Associated Role Definitions]
    C --> E[Approved Procedural Guidance]
    C --> F[Supporting Documentation]
    D --> G[Reviewer or Administrator]
    E --> G
    F --> G
    G --> H[Established Security Administration Process]
```

### Integration Concept

```mermaid
flowchart LR
    A[Imported Role Setup Catalog] --> D[Role Setup Reference]
    B[Approved Reference Documentation] --> D
    C[Reference Maintenance] --> D
    D -. Proposed Navigation .-> E[Targeted Audit]
    D -. Proposed Navigation .-> F[Batch Audit]
```

The reference module will complement existing application capabilities without changing the purpose of the audit engines.

### Security and Design Boundaries

The proposed Role Setup Reference module will:

- Provide informational and procedural reference capabilities.
- Maintain separation from access authorization decisions.
- Preserve existing audit comparison behavior.
- Avoid direct modifications to PeopleSoft.
- Avoid automated role provisioning.
- Avoid automated access approval.
- Maintain appropriate separation between reference data and imported audit snapshots.

The final storage architecture and implementation details will be determined after evaluating existing reference materials and operational requirements.

---

## 4. Version 1.1.0 Development Plan

### Phase 1 - Requirements and Reference Assessment

- [ ] Review existing role setup reference documentation.
- [ ] Identify common documentation structures.
- [ ] Determine required reference fields.
- [ ] Identify supporting resource requirements.
- [ ] Define search and navigation requirements.
- [ ] Establish reference maintenance requirements.
- [ ] Confirm the final feature scope.

### Phase 2 - Architecture and Data Design

- [ ] Define the reference data model.
- [ ] Evaluate document and resource storage options.
- [ ] Define relationships with existing role setup definitions.
- [ ] Evaluate database schema changes.
- [ ] Define migration and compatibility requirements.
- [ ] Define backup and restoration requirements.

### Phase 3 - Backend Implementation

- [ ] Implement reference data management.
- [ ] Implement reference retrieval and search.
- [ ] Implement reference validation.
- [ ] Implement controlled reference updates.
- [ ] Implement required database migrations.
- [ ] Create automated backend tests.

### Phase 4 - Desktop Interface Development

- [ ] Add the Role Setup Reference navigation entry.
- [ ] Create the reference module interface.
- [ ] Implement searchable reference selection.
- [ ] Implement reference detail presentation.
- [ ] Implement associated role presentation.
- [ ] Implement reference maintenance controls.
- [ ] Maintain consistency with existing application styling.

### Phase 5 - Application Integration

- [ ] Integrate the reference module into the existing application.
- [ ] Evaluate contextual navigation from Targeted Audit.
- [ ] Evaluate contextual navigation from Batch Audit.
- [ ] Update backup and restoration functionality as required.
- [ ] Verify existing application behavior remains unchanged.

### Phase 6 - Testing and Validation

- [ ] Execute new feature-specific automated tests.
- [ ] Execute the complete application regression suite.
- [ ] Validate reference search and retrieval.
- [ ] Validate reference maintenance workflows.
- [ ] Validate database migration behavior.
- [ ] Validate historical audit evidence preservation.
- [ ] Validate database backup and restoration.
- [ ] Complete macOS functional validation.
- [ ] Complete Windows functional validation.

### Phase 7 - Packaging and Release

- [ ] Update application version information.
- [ ] Create updated macOS application package.
- [ ] Create updated Windows portable application package.
- [ ] Validate packaged application execution.
- [ ] Verify distribution archive integrity.
- [ ] Update application user documentation.
- [ ] Update technical maintenance documentation.
- [ ] Update release notes and changelog.
- [ ] Update public portfolio documentation.

---

## 5. Future Development Opportunities

The following opportunities may be evaluated after the version 1.1.0 enhancement.

These items represent potential development directions rather than committed release requirements.

| Opportunity | Potential Benefit |
| --- | --- |
| Enhanced audit filtering | Improved navigation of historical audit records |
| Expanded reporting options | Greater flexibility in audit evidence presentation |
| Additional audit analytics | Improved visibility into comparison trends |
| Enhanced reference maintenance | Improved management of procedural information |
| Additional automated tests | Broader regression protection |
| Continued performance optimization | Improved processing efficiency |
| Native Apple Silicon packaging | Expanded macOS compatibility |
| Application signing and notarization | Improved distribution trust |
| Enhanced local data protection | Improved protection of sensitive stored information |

Future enhancements will be evaluated according to operational value, implementation complexity, security requirements, and maintenance impact.

No release version or completion date has been assigned to these opportunities.

---

## 6. Development Lifecycle

Future application releases will follow the established incremental development and validation approach.

```mermaid
flowchart TD
    A[Identify Operational Requirement] --> B[Define Feature Scope]
    B --> C[Design Architecture and Data Model]
    C --> D[Implement Backend Functionality]
    D --> E[Create and Execute Automated Tests]
    E --> F{Backend Validation Successful?}
    F -->|No| D
    F -->|Yes| G[Implement Desktop Interface]
    G --> H[Integrate Application Components]
    H --> I[Execute Regression Tests]
    I --> J{Validation Successful?}
    J -->|No| K[Investigate and Correct]
    K --> I
    J -->|Yes| L[Cross-Platform Validation]
    L --> M[Package Application]
    M --> N[Validate Release Artifacts]
    N --> O[Update Documentation]
    O --> P[Release New Version]
```

### Release Readiness Criteria

A future feature release should satisfy the following criteria:

- Defined functional requirements are implemented.
- New automated tests pass.
- Existing regression tests pass.
- Historical audit evidence remains accessible.
- Database compatibility and migration requirements are addressed.
- Manual functional validation is completed.
- Supported platform builds are validated.
- Release artifacts are inspected and verified.
- User and technical documentation are updated.
- Known limitations are documented.

---

## 7. Roadmap Status

| Milestone | Version | Status |
| --- | --- | --- |
| Core application architecture | 1.0.0 | Completed |
| Security audit engines | 1.0.0 | Completed |
| Historical evidence management | 1.0.0 | Completed |
| Performance optimization | 1.0.0 | Completed |
| Cross-platform deployment | 1.0.0 | Completed |
| Role Setup Reference module | 1.1.0 | Planned |
| Reference integration and maintenance | 1.1.0 | Planned |
| Additional reporting enhancements | TBD | Under consideration |
| Expanded platform compatibility | TBD | Under consideration |
| Additional security enhancements | TBD | Under consideration |

---

## 8. Long-Term Project Direction

PeopleSoft Security Audit is intended to evolve as a focused desktop application supporting security administration and access review activities.

The long-term direction is to improve operational efficiency through centralized reference information, intelligent comparison capabilities, reliable historical evidence, and maintainable application architecture.

Development will continue to prioritize practical requirements over unnecessary feature expansion.

The application will remain a supporting tool for established security governance processes rather than a replacement for organizational authorization and access management procedures.

---

## Repository Scope

This roadmap describes planned development of the operational application.

The public portfolio repository will continue to showcase application architecture, representative code samples, engineering milestones, sanitized screenshots, and validated technical capabilities.

Internal procedural documentation, institutional role definitions, operational datasets, and complete application source code will remain outside the public repository.

The roadmap is subject to change as requirements and development priorities evolve.

---

[Return to Project Overview](README.md) | [View Changelog](CHANGELOG.md) | [Explore Application Features](docs/FEATURES.md)

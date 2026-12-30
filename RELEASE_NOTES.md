# Release Notes

## v1.0.0 - 2026-12-30

### Overview

The initial documented release of the Employee Management System provides an interactive Python CLI for managing employees and related core, attendance, payroll, configuration, security, and reporting data in Microsoft SQL Server.

This release establishes the application architecture, database foundation, migration workflow, interactive user flow, project documentation, and dependency manifest.

### Added

#### Application and CLI

- Interactive authentication menu and masked password prompts.
- Successful-login flow that exits nested authentication menus and continues to company selection.
- Session lifecycle support, including login, logout, in-memory state, and optional file-based session persistence.
- Main dashboard with sections for:
  - Human Resource
  - Attendance
  - Payroll Management
  - Core Management
  - Configuration
  - Security & Access
  - Reports
- Reusable nested menu engine backed by `questionary`.
- Dynamic CRUD menus for discovered domain entities.
- Feature-oriented CLI folders for attendance, core, HR, payroll, reports, security, shared infrastructure, authentication, and menus.

#### Domain workflows

- HR employee, assignment, compensation, allowance, deduction, document, termination, reactivation, and history workflows.
- Attendance timesheet and leave approval/rejection workflows.
- Payroll run, payslip, adjustment, payment, approval, finalization, and void workflows.
- Core company, branch, address, and country workflows.
- Configuration workflows for earnings, deductions, tax rules/brackets/components, pay frequencies, payroll settings, system settings, leave types, work schedules, public holidays, and break policies.
- Security workflows for user activation/deactivation, password reset, role assignment/removal, company membership, and employee linkage.
- Report entry points for employee roster, attendance, leave usage, payroll, statutory deductions, payments, headcount, and roster export.

#### Architecture

- Layered Python structure separating:
  - CLI presentation
  - Application composition
  - Services
  - Repositories
  - DTOs
  - Models
  - Database access
- Dynamic entity handler discovery in `AppContext`.
- Generic repository connection/cursor scope helpers.
- SQL Server database context manager with commit, rollback, close, and connection-timeout behavior.
- Unit of work abstraction for explicit transaction control.
- Authorization context containing roles, permissions, company memberships, and system-administrator status.
- Company filtering for non-administrator users.

#### Database

- Microsoft SQL Server schema for:
  - `core`
  - `hr`
  - `attendance`
  - `payroll`
  - `config`
  - `security`
- Initial `database/schema.sql`.
- Legacy database scripts under `database/Legacy/`.
- ERD images under `docs/`.
- Versioned migration runner supporting:
  - `status`
  - `upgrade`
  - `downgrade`
  - `baseline`
- `-- UP`/`-- DOWN` migration sections.
- Migration checksum validation and duplicate-version detection.
- Initial seed migrations for global lookups, roles/permissions, and an initial administrator.
- 2026 Jamaican tax configuration and a complete fictional December 2026 payroll seed.
- A fictional Jamaican company, branches, employees, attendance, payslips, statutory deductions, payments, and approvals.

#### Configuration and developer experience

- Environment configuration loaded from `.env`.
- `.env.example` SQL Server configuration template.
- Direct runtime dependency manifest in `requirements.txt`:
  - `bcrypt`
  - `pyodbc`
  - `python-dotenv`
  - `questionary`
- Python/Windows/IDE/log/cache/session-oriented `.gitignore`.
- Comprehensive GitHub-facing `README.md` covering system design, setup, database, security, migrations, workflows, limitations, and troubleshooting.

### Changed

- Authentication and dashboard CLI modules were reorganized into feature-specific folders.
- Internal imports were updated to match the reorganized CLI structure.
- Authentication menu behavior was updated so a successful login returns from nested authentication menus instead of redisplaying the authentication/dashboard flow incorrectly.
- README installation instructions now use `requirements.txt`.

### Fixed

- Prevented successful login from falling back into an incorrect nested authentication/main-menu sequence.
- Ensured the login handler returns the authenticated user so nested menus can detect successful authentication.
- Corrected CLI feature-module imports after moving modules into domain folders.

### Upgrade notes

This is the initial release. Existing local checkouts should:

1. Pull the reorganized CLI folder structure.
2. Recreate or update the virtual environment.
3. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and configure SQL Server values.
5. Apply or review database migrations before starting the application.
6. Remove stale local `.session.json` data if authentication state appears incorrect.

Because CLI modules moved, any external scripts importing previous paths such as `src.cli.report_cli` or `src.cli.hr_workflow_cli` must update to the feature-folder paths documented in the README.

### Known limitations

- Automated test coverage is not included in this release.
- No exact-version lock file is included; `requirements.txt` lists direct dependencies.
- Some dashboard workflows contain placeholders or are not fully implemented.
- The current SQL Server connection configuration is oriented toward Windows trusted connections and may require extension for credential-based SQL Server authentication.
- Session persistence uses a local `.session.json` file and is not a production-grade session store.
- Production security hardening, password-storage review, authorization enforcement review, audit logging, and operational monitoring are still required.
- The Unit of Work implementation should be reviewed and tested before use in complex transactions.
- The project does not currently include a license file.

### Compatibility

- Target platform: Windows development environment
- Language: Python
- Database: Microsoft SQL Server
- Runtime dependencies:
  - `bcrypt`
  - `pyodbc`
  - `python-dotenv`
  - `questionary`

### Release status

This release is suitable as an initial learning/reference implementation and foundation for further development. Production deployment requires the security, testing, dependency-locking, and operational work listed above.

# Employee Management System

An interactive, terminal-based employee management application for Microsoft SQL Server. The system uses Python, `questionary`, `pyodbc`, and a layered architecture that separates CLI presentation, application workflows, business services, DTO/model validation, repositories, and database access.

The application is intended for learning and for use as a foundation for a larger employee-management platform. It currently provides authentication, company selection, authorization-aware dashboards, CRUD-style entity management, HR workflows, attendance workflows, payroll workflows, security administration, configuration helpers, and reports.

## Table of contents

- [System overview](#system-overview)
- [Implemented capabilities](#implemented-capabilities)
- [Architecture](#architecture)
- [Project structure](#project-structure)
- [Domain and database design](#domain-and-database-design)
- [Application flow](#application-flow)
- [Security and authorization](#security-and-authorization)
- [Configuration](#configuration)
- [Installation](#installation)
- [Database setup](#database-setup)
- [Running the application](#running-the-application)
- [Migrations](#migrations)
- [CLI navigation](#cli-navigation)
- [Development notes](#development-notes)
- [Known limitations](#known-limitations)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## System overview

The project is a console application, not a web application or REST API. On startup it creates a database/session context, presents authentication menus, loads the authenticated user's authorization data, allows company selection, and opens a role-aware dashboard.

The top-level entry points are:

- `main.py`
- `run_cli.py`

They both compose the same application dependencies and run the interactive CLI.

The runtime dependency chain is generally:

```text
CLI menu/input
    -> workflow or entity CLI
    -> service
    -> repository
    -> SQL Server through pyodbc
```

The application uses Microsoft SQL Server schemas to organize domains:

- `core`
- `hr`
- `attendance`
- `payroll`
- `config`
- `security`

## Implemented capabilities

### Authentication and session

- Interactive login
- Password input masking through `questionary`
- In-memory authenticated session
- Optional session persistence in `.session.json`
- Session restoration support
- Logout and session cleanup

### Company and authorization context

- Loads company memberships and authorization data after login
- Supports system-administrator access
- Restricts non-administrator users to authorized companies
- Provides company selection before dashboard startup
- Maintains the selected company in the session

### Core management

- Company CRUD through dynamically generated entity handlers
- Branch, address, and country management
- Quick-create workflows for core entities

### Human resources

- Employee management
- Employee assignment management
- Compensation management
- Allowances and deductions
- Employee document handling
- Employee termination/reactivation workflows
- Active assignment and compensation-history views

### Attendance

- Timesheet management
- Employee leave management
- Timesheet approval/rejection workflows
- Leave approval/rejection workflows

### Payroll

- Payroll run management
- Payslip management
- Payslip adjustments
- Payslip payments
- Payslip approval/finalization/void workflows

### Configuration

- Earning and deduction types
- Tax rules and tax brackets
- Tax components
- Pay frequencies
- Payroll settings
- System settings
- Leave types
- Work schedules
- Public holidays
- Break policies and break-policy rules

### Security and access

- User creation
- User activation/deactivation
- Password reset
- Role assignment/removal
- Company membership assignment/removal
- Employee linkage
- Role and permission CRUD entry points

### Reports

- Employee roster
- Attendance summary
- Leave usage
- Payroll register
- Payroll period totals
- Statutory deduction summary
- Payment status
- Headcount
- Employee roster export

## Architecture

### Layered design

The codebase follows a conventional layered structure.

#### Presentation and CLI

`src/cli/` contains interactive menus and workflows.

- `auth/`: authentication prompts and login handling
- `menu/`: reusable menu engine and application/dashboard menu construction
- `attendance/`: attendance workflow commands
- `core/`: core/configuration workflow commands
- `hr/`: HR administrative and workflow commands
- `payroll/`: payroll workflow commands
- `reports/`: report and export commands
- `security/`: security administration commands
- `shared/`: shared CLI infrastructure such as dynamic entity CRUD

The reusable `Menu` class renders `questionary` choices and dispatches a selected option to a callable. Nested menus use the same mechanism.

#### Application composition

`src/cli/app_context.py` creates dynamic entity handlers from repository/service/dto modules. `main.py` and `run_cli.py` construct the concrete repositories, services, workflows, authorization context, and CLI objects.

The dynamic entity system:

1. Finds repository modules by schema.
2. Imports the matching service module.
3. Discovers the repository, service, create DTO, and update DTO classes.
4. Builds an `EntityCLI` handler for each entity.
5. Registers handlers in schema/entity maps for dashboard menus.

This reduces repetitive CRUD wiring, while workflows that require domain-specific behavior remain explicit.

#### Services

`src/services/` contains business operations and validation. Services receive repositories and expose domain operations consumed by CLI handlers.

Services are grouped by domain:

- `core`
- `hr`
- `attendance`
- `payroll`
- `config`
- `security`

#### Repositories

`src/repository/` contains SQL Server data access. Repositories use `pyodbc` cursors and execute domain-specific queries.

`GenericRepository` provides connection scopes and cursor lifecycle helpers. Repositories can use an injected connection or open a connection through `Database`.

#### DTOs

`src/dto/` contains dataclasses used at application boundaries. Create and update DTOs provide structured input for CLI/entity operations, while response DTOs carry retrieved records.

DTO classes are grouped in the same domain folders as repositories and services.

#### Models

`src/models/` contains Python model classes representing database entities. DTO conversion and repository/service code use these domain types.

#### Database access

`src/database/database.py` owns SQL Server connection creation and transaction commit/rollback behavior.

The `Database.connection()` context manager:

- Opens a `pyodbc` connection
- Yields the connection
- Commits on successful exit when `auto_commit=True`
- Rolls back on errors
- Always closes the connection

`UnitOfWork` supports explicit transaction control for callers that need commit/rollback semantics.

#### Configuration

`src/config/settings.py` loads environment settings from `.env` using `python-dotenv`.

`src/config/database_config.py` converts settings into SQL Server `pyodbc` connection strings for both the configured database and the `master` database.

### Dependency direction

The intended dependency direction is:

```text
CLI -> services/workflows -> repositories -> database
             |
             -> DTOs/models
```

CLI code should not directly perform data access. Repository implementations should own SQL details, while services should own domain behavior and validation.

## Project structure

```text
Employee_Management_System/
|-- main.py                         # Primary application entry point
|-- run_cli.py                      # Alternate application entry point
|-- README.md
|-- .gitignore
|-- .env.example                    # Environment variable template
|-- database/
|   |-- schema.sql                  # Initial SQL Server schema
|   `-- Legacy/                     # Legacy numbered schema scripts
|-- migration/
|   |-- migration_runner.py         # Migration CLI
|   `-- versions/                   # Versioned UP/DOWN migrations
|-- docs/
|   |-- ERD.png
|   `-- Final ERD.png
|-- src/
|   |-- cli/
|   |   |-- app_context.py
|   |   |-- session.py
|   |   |-- auth/
|   |   |-- menu/
|   |   |-- attendance/
|   |   |-- core/
|   |   |-- hr/
|   |   |-- payroll/
|   |   |-- reports/
|   |   |-- security/
|   |   `-- shared/
|   |-- config/
|   |-- database/
|   |-- dto/
|   |-- models/
|   |-- repository/
|   `-- services/
`-- Remaining                        # Unstructured local notes/artifacts
```

The `Remaining` path is a local content item rather than a Python package and should be reviewed before packaging or publishing.

## Domain and database design

The SQL Server schema is split into six logical domains.

### `core`

- Countries
- Addresses
- Companies
- Branches

Supports organization/location foundations and common company structures.

### `hr`

- Departments
- Positions
- Employees
- Employee assignments
- Employee compensation
- Allowances
- Deductions
- Employee documents

Supports employee identity, organization placement, compensation, and employment documents.

### `attendance`

- Work schedules
- Schedule assignments
- Break policies and rules
- Timesheets
- Attendance records
- Employee breaks
- Leave types
- Employee leaves
- Public holidays

Supports scheduling, attendance, break, holiday, and leave workflows.

### `payroll`

- Payroll periods
- Payroll runs
- Payslips
- Payslip earnings
- Payslip deductions
- Statutory deductions
- Adjustments
- Payments
- Approvals

Supports payroll processing and payslip lifecycle management.

### `config`

- Earning types
- Deduction types
- Pay frequencies
- Payroll settings
- System settings
- Tax brackets
- Tax rules
- Tax rule components

Supports configurable payroll and system rules.

### `security`

- Users
- Roles
- Permissions
- Role permissions
- Company users
- User roles
- Refresh tokens
- Authorization queries/data

Supports authentication, role/permission assignment, company membership, and refresh-token-related state.

The ERD images in `docs/` provide visual reference for the database relationships.

## Application flow

### Startup

1. `main.py` or `run_cli.py` starts.
2. `Database` reads SQL Server settings.
3. `SessionManager` creates the session state.
4. `AppContext` discovers repositories/services/DTOs and creates entity handlers.
5. Authentication menus are built.
6. The user selects Authentication and logs in.

### Authentication

1. The user enters an email and password.
2. `AuthCLI` calls `UsersService`.
3. A successful login invokes `SessionManager.login()`.
4. The login menu exits and control returns to the application loop.
5. The application loads authorization data for the user.

### Company selection

1. Company memberships/authorization are loaded.
2. System administrators receive all companies.
3. Other users receive only authorized companies.
4. The user selects a company.
5. The selected company is stored in the session.

If no companies are available, the application selects a system context.

### Dashboard

The dashboard exposes:

- Human Resource
- Attendance
- Payroll Management
- Core Management
- Configuration
- Security & Access
- Reports
- Exit Application

Entity modules expose dynamically generated Add, View All, Find, Update, and Delete operations. Workflow-specific options are attached explicitly.

### Logout and exit

Exiting the dashboard logs the user out and clears in-memory session state. The application loop can then return to authentication or terminate depending on menu selection.

## Security and authorization

The application uses server-side authorization data loaded for the authenticated user.

An `AuthorizationContext` contains:

- User ID
- Roles
- Permissions
- Authorized companies
- System-administrator status

Authorization behavior includes:

- System administrators bypass company restrictions.
- Non-administrators are filtered to their active company memberships.
- Permission checks support named permission strings.
- Session state tracks the selected company.

Sensitive configuration, passwords, and session data must not be committed. `.env` and `.session.json` are intentionally ignored.

This project is a learning/CLI foundation. Before production use, security should be reviewed for password storage, password-change flows, secret handling, session persistence, authorization enforcement at repository/service boundaries, input validation, audit logging, SQL injection review, and least-privilege database access.

## Configuration

The application loads environment values from a root `.env` file. The repository includes `.env.example` as a template.

Configuration values:

| Variable | Purpose |
|---|---|
| `ENVIRONMENT` | Application environment name |
| `DEBUG` | Debug-mode setting |
| `DB_DRIVER` | SQL Server ODBC driver name |
| `DB_SERVER` | SQL Server host or instance |
| `DB_NAME` | Application database name |
| `DB_TRUST_CONNECTION` | Enables Windows integrated authentication when set appropriately |
| `DB_TRUST_CERTIFICATE` | Controls SQL Server certificate trust |
| `DB_ENCRYPT` | Controls encrypted SQL Server connections |

Example:

```dotenv
ENVIRONMENT=development
DEBUG=false

DB_DRIVER=ODBC Driver 18 for SQL Server
DB_SERVER=localhost
DB_NAME=EmployeeManagementDB
DB_TRUST_CONNECTION=yes
DB_TRUST_CERTIFICATE=yes
DB_ENCRYPT=no
```

For SQL Server authentication rather than Windows integrated authentication, the current `DatabaseConfig` connection-string implementation may require extension to include username/password settings or an alternative credential strategy. Do not place production credentials in source control.

## Installation

### Prerequisites

- Windows recommended for the current SQL Server/ODBC setup
- Python 3.10 or newer recommended
- Microsoft SQL Server or SQL Server LocalDB/Express
- A compatible Microsoft ODBC Driver for SQL Server
- `pip`

### Create a virtual environment

From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If script execution is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

Install the direct runtime dependencies from the repository dependency manifest:

```powershell
python -m pip install -r requirements.txt
```

The current manifest lists direct runtime dependencies. Pin exact versions or generate a lock file before reproducible production deployments.

### Verify ODBC drivers

In PowerShell:

```powershell
Get-OdbcDriver
```

Confirm that the driver named in `DB_DRIVER` is installed.

## Database setup

### Create/configure the database

The initial schema script is:

```text
database/schema.sql
```

Execute it using SQL Server Management Studio, `sqlcmd`, or another SQL Server client. It creates `EmployeeManagementDB` and the application schemas/tables.

The repository also contains legacy scripts in `database/Legacy/` and versioned migrations in `migration/versions/`.

### Apply migrations

Check migration status:

```powershell
python -m migration.migration_runner status
```

Apply pending migrations:

```powershell
python -m migration.migration_runner upgrade
```

Rollback the latest migration:

```powershell
python -m migration.migration_runner downgrade
```

Migration files use `-- UP` and `-- DOWN` sections. Migration checksums are recorded in `dbo.SchemaMigrations`, and modified applied migrations are rejected.

### Initial application data

Versioned seed migrations include:

- Global lookups
- Roles and permissions
- Initial administrator data
- 2026 Jamaican tax configuration
- Fictional Jamaican demo company, employees, attendance, payroll, payslips, approvals, and payments

Migration `004_seed_jamaica_demo_data.sql` seeds:

- A fictional company and Kingston branch
- Fictional employee identities and linked demo users
- Departments and positions
- 2026 Jamaican PAYE, NIS, NHT, Education Tax, and HEART components
- A December 2026 monthly payroll period and finalized payroll run
- Five payslips with statutory deductions
- Attendance records and timesheets
- Leave and public-holiday records
- Payment and approval records

The 2026 tax figures are sourced from the supplied iCalculator reference: https://jm.icalculator.com/income-tax-rates/2026.html. They are demonstration values and should be verified against current official Jamaica Tax Administration guidance before production use.

Review these migrations before applying them to a production or shared environment.

## Running the application

Activate the virtual environment and run:

```powershell
python main.py
```

or:

```powershell
python run_cli.py
```

Use arrow keys or shortcuts in `questionary` menus, and follow prompts to authenticate and navigate domains.

## Migrations

Migration filenames must match:

```text
<numeric-version>_<name>.sql
```

Examples:

```text
001_seed_global_lookups.sql
002_seed_roles_permissions.sql
003_seed_initial_administrator.sql
```

Migration behavior:

- Migration files are sorted numerically by version.
- Duplicate versions are rejected.
- Applied checksums are compared against current file contents.
- Applied migrations are skipped.
- Rollback uses the latest applied version.
- Rollback of the baseline is explicitly blocked.

## CLI navigation

The CLI is menu-driven:

- Arrow keys move through choices.
- Number shortcuts may be used where supported.
- Enter confirms a selection.
- Cancelling/escaping may return to a previous menu or exit a prompt.
- Nested menu exit labels return to the parent menu.

The dynamic entity menus provide:

- Add
- View All
- Find by ID
- Update
- Delete

Workflow-specific menu entries are attached to the relevant HR, attendance, payroll, configuration, security, or report section.

## Development notes

### Adding a repository/service/DTO entity

For a conventional CRUD entity:

1. Add the SQL table/domain definition.
2. Add a model in `src/models/<schema>/`.
3. Add create/update/response DTOs in `src/dto/<schema>/`.
4. Add a repository in `src/repository/<schema>/`.
5. Add a service in `src/services/<schema>/`.
6. Follow existing naming conventions so `AppContext` can discover and build the entity handler.

`AppContext` discovers repositories by files ending in `_repository.py`, then expects a matching service module and DTO module.

### Adding a workflow

1. Create or update the relevant CLI workflow under `src/cli/<domain>/`.
2. Add any required service/repository operations.
3. Wire the workflow into `main.py`/`run_cli.py`.
4. Attach callable methods to the appropriate menu in `src/cli/menu/cli_menu.py`.

### Adding a report

1. Implement query/data access in `src/repository/report_repository.py` or a focused report repository.
2. Implement presentation/export behavior in `src/cli/reports/report_cli.py`.
3. Add the menu option in `build_dashboard_menu()`.

### Coding conventions

- Keep SQL access in repositories.
- Keep reusable business behavior in services.
- Keep terminal prompts in CLI modules.
- Use DTOs for structured input/output.
- Use explicit domain exceptions or validation errors where practical.
- Keep environment-specific values out of source control.
- Avoid committing generated logs, caches, databases, sessions, or IDE files.

## Known limitations

- No automated test suite is currently present in the repository.
- No dependency manifest (`requirements.txt`, `pyproject.toml`, or Pipenv file) is present.
- Configuration booleans are read through `os.getenv()` and require careful handling in deployment.
- The current `DatabaseConfig` connection string uses Windows trusted connection semantics and may need extension for SQL Server credential-based authentication.
- Some menus contain placeholders or “coming soon” paths.
- Report and workflow implementations may be incomplete relative to the dashboard labels.
- Unit of work behavior includes explicit rollback/commit handling that should be tested and reviewed before relying on it for complex transactions.
- Session persistence is file-based (`.session.json`) and should not be treated as a secure production session store.
- Password storage, authorization enforcement, auditability, and production hardening require review.

## Troubleshooting

### `Driver not configured`

Set `DB_DRIVER` in `.env` to an installed ODBC driver name.

### `Database server not configured`

Set `DB_SERVER` in `.env`.

### `Database name not configured`

Set `DB_NAME` in `.env`.

### ODBC driver or connection errors

- Confirm SQL Server is running.
- Confirm the configured server/instance is reachable.
- Verify the ODBC driver with `Get-OdbcDriver`.
- Confirm trusted connection settings.
- Confirm the SQL Server allows the configured authentication mode.
- Check firewall/network settings.

### Import errors

Run from the repository root and confirm the virtual environment is active:

```powershell
python -c "import questionary, pyodbc, dotenv; print('Dependencies OK')"
```

### Migration errors

- Confirm `DB_SERVER` and `DB_NAME` are correct.
- Confirm the database user can create/modify tables.
- Confirm migration filenames and `-- UP`/`-- DOWN` markers.
- Do not modify an applied migration checksum.

### Session issues

Delete the ignored local `.session.json` file if it contains stale session data:

```powershell
Remove-Item -ErrorAction SilentlyContinue .session.json
```

## Contributing

1. Create a focused feature/fix branch.
2. Keep changes within the existing architecture.
3. Update DTOs, services, repositories, CLI menus, and migrations together when the schema/API changes.
4. Add tests for new behavior.
5. Update this README and `.env.example` when configuration or setup changes.
6. Do not commit `.env`, `.session.json`, database files, logs, virtual environments, caches, or credentials.

## Release notes

See [RELEASE_NOTES.md](RELEASE_NOTES.md) for version history and upgrade guidance.

## License

No license file is currently included. Add a license before distributing or publishing the project publicly.

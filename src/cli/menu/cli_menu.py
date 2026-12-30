from src.cli.menu.menu import Menu
from src.cli.auth.auth_cli import AuthCLI
from src.cli.session import SessionManager

def build_auth_menu(auth_cli: AuthCLI)-> Menu:

    auth_menu = Menu(
        title='User Authentication - Choose an action',
        options={
            'Login': auth_cli.handle_user_login
        },
        exit_label='Back to Main Menu',
        exit_after_action=True
    )

    return Menu(
        title='Employee Management System',
        options={
            'Authentication': auth_menu.run,
        },
        exit_label='Exit Application',
        exit_after_action=True,
    )
def _build_crud_menu(entity_name: str, cli_handler) -> Menu:
    return Menu(
        title=f"{entity_name} — Choose an action:",
        options={
            f"Add {entity_name}": cli_handler.handle_create,
            f"View All {entity_name}s": cli_handler.handle_list,
            f"Find {entity_name} by ID": cli_handler.handle_get,
            f"Update {entity_name}": cli_handler.handle_update,
            f"Delete {entity_name}": cli_handler.handle_delete,
        },
        exit_label="← Back",
    )


def _coming_soon(name: str):
    return lambda: print(f"\n[{name}] CLI screen coming soon...")

def _entity_menu(title: str, handlers: dict) -> Menu:
    options = {}
    for entity_name, handler in sorted(handlers.items()):
        options[f"{entity_name}"] = _build_crud_menu(entity_name, handler).run
    return Menu(
        title=title,
        options=options,
        exit_label="← Back to Dashboard",
    )


def build_dashboard_menu(
    session: SessionManager,
    handlers: dict | None = None,
    report_cli=None,
    security_admin_cli=None,
    core_config_cli=None,
    hr_admin_cli=None,
    hr_workflow_cli=None,
    attendance_workflow_cli=None,
    payroll_workflow_cli=None
) -> Menu:
    handlers = handlers or {}
    schema_handlers = {
        schema: {
            name: handler
            for name, handler in entity_handlers.items()
        }
        for schema, entity_handlers in handlers.items()
    }

    # 1. Attendance Schema Menu
    attendance_menu = _entity_menu(
        "Attendance — Select a module:",
        schema_handlers.get("attendance", {})
    )

    if attendance_workflow_cli is not None:
        attendance_menu.options["Approve Timesheet"] = attendance_workflow_cli.approve_timesheet
        attendance_menu.options["Reject Timesheet"] = attendance_workflow_cli.reject_timesheet
        attendance_menu.options["Approve Leave"] = attendance_workflow_cli.approve_leave
        attendance_menu.options["Reject Leave"] = attendance_workflow_cli.reject_leave


    # 2. Configuration Schema Menu
    config_menu = _entity_menu(
        "Configuration — Select a module:",
        schema_handlers.get("config", {})
    )

    if core_config_cli is not None:
        config_menu.options["Quick Create Earning Type"] = core_config_cli.create_earning_type
        config_menu.options["Quick Create Deduction Type"] = core_config_cli.create_deduction_type
        config_menu.options["Quick Create Tax Rule"] = core_config_cli.create_tax_rule
        config_menu.options["Quick Create Tax Bracket"] = core_config_cli.manage_tax_bracket
        config_menu.options["Quick Create Tax Component"] = core_config_cli.manage_tax_component
        config_menu.options["Quick Create Pay Frequency"] = core_config_cli.manage_pay_frequency
        config_menu.options["Quick Create Payroll Setting"] = core_config_cli.manage_payroll_setting
        config_menu.options["Quick Create System Setting"] = core_config_cli.manage_system_setting
        config_menu.options["Quick Create Leave Type"] = core_config_cli.manage_leave_type
        config_menu.options["Quick Create Work Schedule"] = core_config_cli.manage_work_schedule
        config_menu.options["Quick Create Public Holiday"] = core_config_cli.manage_public_holiday
        config_menu.options["Quick Create Break Policy"] = core_config_cli.manage_break_policy
        config_menu.options["Quick Create Break Policy Rule"] = core_config_cli.manage_break_policy_rule


    # 3. Core Management Schema Menu
    core_menu = _entity_menu(
        "Core Management — Select a module:",
        schema_handlers.get("core", {})
    )

    if core_config_cli is not None:
        core_menu.options["Quick Create Company"] = core_config_cli.create_company
        core_menu.options["Quick Create Branch"] = core_config_cli.create_branch
        core_menu.options["Quick Create Address"] = core_config_cli.manage_address
        core_menu.options["Quick Create Country"] = core_config_cli.manage_country


    # 4. Human Resource Schema Menu
    hr_menu = _entity_menu(
        "Human Resource — Select a module:",
        schema_handlers.get("hr", {})
    )

    if hr_admin_cli is not None:
        hr_menu.options["Create Employee"] = hr_admin_cli.create_employee
        hr_menu.options["Assign Employee"] = hr_admin_cli.assign_employee
        hr_menu.options["Set Compensation"] = hr_admin_cli.set_compensation
        hr_menu.options["Add Allowance"] = hr_admin_cli.add_allowance
        hr_menu.options["Add Deduction"] = hr_admin_cli.add_deduction
        hr_menu.options["Add Employee Document"] = hr_admin_cli.upload_document

    if hr_workflow_cli is not None:
        hr_menu.options["Terminate Employee"] = hr_workflow_cli.terminate_employee
        hr_menu.options["Reactivate Employee"] = hr_workflow_cli.reactivate_employee
        hr_menu.options["View Active Assignments"] = hr_workflow_cli.active_assignments
        hr_menu.options["View Compensation History"] = hr_workflow_cli.compensation_history


    # 5. Payroll Management Schema Menu
    payroll_menu = _entity_menu(
        "Payroll Management — Select a module:",
        schema_handlers.get("payroll", {})
    )

    if payroll_workflow_cli is not None:
        payroll_menu.options["Start Payroll Run"] = payroll_workflow_cli.start_run
        payroll_menu.options["Complete Payroll Run"] = payroll_workflow_cli.complete_run
        payroll_menu.options["Approve Payslip"] = payroll_workflow_cli.approve_payslip
        payroll_menu.options["Finalize Payslip"] = payroll_workflow_cli.finalize_payslip
        payroll_menu.options["Void Payslip"] = payroll_workflow_cli.void_payslip
        payroll_menu.options["Add Payslip Adjustment"] = payroll_workflow_cli.add_adjustment
        payroll_menu.options["Record Payslip Payment"] = payroll_workflow_cli.record_payment
        payroll_menu.options["Record Payslip Approval"] = payroll_workflow_cli.record_approval


    # 6. Security Schema Menu
    security_options = {
        "Create User": security_admin_cli.create_user if security_admin_cli else _coming_soon("Create User"),
        "Activate User": security_admin_cli.activate_user if security_admin_cli else _coming_soon("Activate User"),
        "Deactivate User": security_admin_cli.deactivate_user if security_admin_cli else _coming_soon("Deactivate User"),
        "Reset Password": security_admin_cli.reset_password if security_admin_cli else _coming_soon("Reset Password"),
        "Assign Role": security_admin_cli.assign_role if security_admin_cli else _coming_soon("Assign Role"),
        "Remove Role": security_admin_cli.remove_role if security_admin_cli else _coming_soon("Remove Role"),
        "Assign Company Membership": security_admin_cli.assign_company if security_admin_cli else _coming_soon("Assign Company Membership"),
        "Remove Company Membership": security_admin_cli.remove_company if security_admin_cli else _coming_soon("Remove Company Membership"),
        "Link Employee": security_admin_cli.link_employee if security_admin_cli else _coming_soon("Link Employee"),
    }
    security_menu = Menu(
        title="Security & Access — Select a module:",
        options={
            **security_options,
            "Roles": _build_crud_menu("Role", schema_handlers.get("security", {}).get("Roles")).run
                if schema_handlers.get("security", {}).get("Roles") else _coming_soon("Roles"),
            "Permissions": _build_crud_menu("Permission", schema_handlers.get("security", {}).get("Permissions")).run
                if schema_handlers.get("security", {}).get("Permissions") else _coming_soon("Permissions"),
        },
        exit_label="← Back to Dashboard",
    )

    reports_menu = Menu(
        title="Reports — Select a report:",
        options={
            "Employee Roster": report_cli.employee_roster if report_cli else _coming_soon("Employee Roster"),
            "Attendance Summary": report_cli.attendance_summary if report_cli else _coming_soon("Attendance Summary"),
            "Leave Usage": report_cli.leave_usage if report_cli else _coming_soon("Leave Usage"),
            "Payroll Register": report_cli.payroll_register if report_cli else _coming_soon("Payroll Register"),
            "Payroll Period Totals": report_cli.payroll_period_totals if report_cli else _coming_soon("Payroll Period Totals"),
            "Statutory Deduction Summary": report_cli.statutory_deduction_summary if report_cli else _coming_soon("Statutory Deduction Summary"),
            "Payment Status": report_cli.payment_status if report_cli else _coming_soon("Payment Status"),
            "Headcount": report_cli.headcount if report_cli else _coming_soon("Headcount"),
            "Export Employee Roster": report_cli.export_employee_roster if report_cli else _coming_soon("Export Employee Roster"),
        },
        exit_label="← Back to Dashboard",
    )


    # Top-Level Dashboard Menu
    user_email = session.current_user.email if session.current_user else "User"

    return Menu(
        title=f"Main Dashboard ({user_email}) — Choose a section:",
        options={
            "Human Resource": hr_menu.run,
            "Attendance": attendance_menu.run,
            "Payroll Management": payroll_menu.run,
            "Core Management": core_menu.run,
            "Configuration": config_menu.run,
            "Security & Access": security_menu.run,
            "Reports": reports_menu.run,
        },
        exit_label="Exit Application",
    )
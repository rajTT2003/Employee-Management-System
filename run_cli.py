import questionary

from src.cli.app_context import AppContext
from src.cli.auth.auth_cli import AuthCLI
from src.cli.menu.cli_menu import build_auth_menu, build_dashboard_menu
from src.cli.reports.report_cli import ReportCLI
from src.cli.security.security_admin_cli import SecurityAdminCLI
from src.cli.core.core_config_cli import CoreConfigCLI
from src.cli.hr.hr_admin_cli import HRAdminCLI
from src.cli.hr.hr_workflow_cli import HRWorkflowCLI
from src.cli.attendance.attendance_workflow_cli import AttendanceWorkflowCLI
from src.cli.payroll.payroll_workflow_cli import PayrollWorkflowCLI
from src.repository.hr.employeeAssignments_repository import EmployeeAssignmentsRepository
from src.repository.hr.employeeCompensations_repository import EmployeeCompensationsRepository
from src.repository.hr.employees_repository import EmployeesRepository
from src.repository.attendance.timesheets_repository import TimesheetsRepository
from src.repository.attendance.employeeLeaves_repository import EmployeeLeavesRepository
from src.services.hr.employeeAssignments_service import EmployeeAssignmentsService
from src.services.hr.employeeCompensations_service import EmployeeCompensationsService
from src.services.hr.employees_service import EmployeesService
from src.services.attendance.timesheets_service import TimesheetsService
from src.services.attendance.employeeLeaves_service import EmployeeLeavesService
from src.repository.payroll.payrollRuns_repository import PayrollRunsRepository
from src.repository.payroll.payslips_repository import PayslipsRepository
from src.repository.payroll.payslipAdjustments_repository import PayslipAdjustmentsRepository
from src.repository.payroll.payslipPayments_repository import PayslipPaymentsRepository
from src.repository.payroll.payslipApprovals_repository import PayslipApprovalsRepository
from src.services.payroll.payrollRuns_service import PayrollRunsService
from src.services.payroll.payslips_service import PayslipsService
from src.services.payroll.payslipAdjustments_service import PayslipAdjustmentsService
from src.services.payroll.payslipPayments_service import PayslipPaymentsService
from src.services.payroll.payslipApprovals_service import PayslipApprovalsService
from src.cli.session import SessionManager
from src.database.database import Database
from src.services.security.users_service import UsersService
from src.repository.security.users_repository import UsersRepository
from src.repository.core.companies_repository import CompaniesRepository
from src.services.core.companies_service import CompaniesService
from src.repository.report_repository import ReportRepository
from src.repository.security.companyUsers_repository import CompanyUsersRepository
from src.repository.security.userRoles_repository import UserRolesRepository
from src.repository.security.authorization_repository import AuthorizationRepository
from src.services.security.authorization_service import AuthorizationService
from src.services.security.companyUsers_service import CompanyUsersService
from src.services.security.userRoles_service import UserRolesService


def main() -> None:
    database = Database()
    session = SessionManager()
    app_context = AppContext(database, session)

    users_repository = UsersRepository(database)
    users_service = UsersService(users_repository)
    auth_cli = AuthCLI(
        users_service,
        on_login_success=lambda user: session.login(user)
    )

    auth_menu = build_auth_menu(auth_cli)
    companies_service = CompaniesService(CompaniesRepository(database))
    report_cli = ReportCLI(ReportRepository(database), session)
    authorization_service = AuthorizationService(AuthorizationRepository(database))
    security_admin_cli = SecurityAdminCLI(
        session,
        users_service,
        CompanyUsersService(CompanyUsersRepository(database)),
        UserRolesService(UserRolesRepository(database))
    )
    core_config_cli = CoreConfigCLI(session, app_context.handlers)
    hr_admin_cli = HRAdminCLI(session, app_context.handlers)
    hr_workflow_cli = HRWorkflowCLI(
        session,
        EmployeesService(EmployeesRepository(database)),
        EmployeeAssignmentsService(EmployeeAssignmentsRepository(database)),
        EmployeeCompensationsService(EmployeeCompensationsRepository(database))
    )
    attendance_workflow_cli = AttendanceWorkflowCLI(
        TimesheetsService(TimesheetsRepository(database)),
        EmployeeLeavesService(EmployeeLeavesRepository(database))
    )
    payroll_workflow_cli = PayrollWorkflowCLI(
        PayrollRunsService(PayrollRunsRepository(database)),
        PayslipsService(PayslipsRepository(database)),
        PayslipAdjustmentsService(PayslipAdjustmentsRepository(database)),
        PayslipPaymentsService(PayslipPaymentsRepository(database)),
        PayslipApprovalsService(PayslipApprovalsRepository(database))
    )

    while True:
        auth_menu.run()
        if not session.is_authenticated:
            break

        authorization = authorization_service.load(session.current_user.user_id)
        session.set_authorization(authorization)

        company_options = (
            companies_service.get_all_companies()
            if authorization.is_system_administrator
            else [
                company
                for company in companies_service.get_all_companies()
                if authorization.can_access_company(authorization, company.company_id)
            ]
        )
        choices = [
            questionary.Choice(
                title=f"{company.company_name} ({company.company_id})",
                value=company
            )
            for company in company_options
        ]

        if choices:
            selected_company = questionary.select(
                'Select Company:',
                choices=choices
            ).ask()
            if selected_company is None:
                session.logout()
                continue
            session.set_company(
                selected_company.company_id,
                selected_company.company_name
            )
        else:
            session.set_company(0, 'System')

        dashboard = build_dashboard_menu(
            session,
            app_context.handlers,
            report_cli,
            security_admin_cli,
            core_config_cli,
            hr_admin_cli,
            hr_workflow_cli,
            attendance_workflow_cli,
            payroll_workflow_cli
        )
        dashboard.run()
        session.logout()


if __name__ == '__main__':
    main()
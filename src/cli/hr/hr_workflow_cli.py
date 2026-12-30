from datetime import date

import questionary

from src.cli.session import SessionManager
from src.services.hr.employeeAssignments_service import EmployeeAssignmentsService
from src.services.hr.employeeCompensations_service import EmployeeCompensationsService
from src.services.hr.employees_service import EmployeesService


class HRWorkflowCLI:
    def __init__(
        self,
        session: SessionManager,
        employees_service: EmployeesService,
        assignments_service: EmployeeAssignmentsService,
        compensations_service: EmployeeCompensationsService
    ):
        self._session = session
        self._employees = employees_service
        self._assignments = assignments_service
        self._compensations = compensations_service

    def terminate_employee(self) -> None:
        try:
            employee_id = int(questionary.text('Employee ID:').ask())
            termination_date = date.fromisoformat(
                questionary.text('Termination date (YYYY-MM-DD):').ask()
            )
            result = self._employees.terminate_employee(employee_id, termination_date)
            print('Employee terminated.' if result else 'Employee not found.')
        except (TypeError, ValueError) as error:
            print(f'Terminate employee failed: {error}')

    def reactivate_employee(self) -> None:
        try:
            employee_id = int(questionary.text('Employee ID:').ask())
            result = self._employees.reactivate_employee(employee_id)
            print('Employee reactivated.' if result else 'Employee not found.')
        except (TypeError, ValueError) as error:
            print(f'Reactivate employee failed: {error}')

    def active_assignments(self) -> None:
        try:
            employee_id = int(questionary.text('Employee ID:').ask())
            records = self._assignments.get_active_for_employee(employee_id)
            for record in records:
                print(record)
        except (TypeError, ValueError) as error:
            print(f'Assignment lookup failed: {error}')

    def compensation_history(self) -> None:
        try:
            employee_id = int(questionary.text('Employee ID:').ask())
            records = self._compensations.get_history_for_employee(employee_id)
            for record in records:
                print(record)
        except (TypeError, ValueError) as error:
            print(f'Compensation history failed: {error}')

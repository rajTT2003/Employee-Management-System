import questionary

from src.services.attendance.employeeLeaves_service import EmployeeLeavesService
from src.services.attendance.timesheets_service import TimesheetsService


class AttendanceWorkflowCLI:
    def __init__(
        self,
        timesheets_service: TimesheetsService,
        employee_leaves_service: EmployeeLeavesService
    ):
        self._timesheets = timesheets_service
        self._employee_leaves = employee_leaves_service

    def approve_timesheet(self) -> None:
        try:
            timesheet_id = int(questionary.text('Timesheet ID:').ask())
            approved_by = int(questionary.text('Approver User ID:').ask())
            result = self._timesheets.approve_timesheet(timesheet_id, approved_by)
            print('Timesheet approved.' if result else 'Timesheet not found.')
        except (TypeError, ValueError) as error:
            print(f'Approve timesheet failed: {error}')

    def reject_timesheet(self) -> None:
        try:
            timesheet_id = int(questionary.text('Timesheet ID:').ask())
            approved_by = int(questionary.text('Approver User ID:').ask())
            result = self._timesheets.reject_timesheet(timesheet_id, approved_by)
            print('Timesheet rejected.' if result else 'Timesheet not found.')
        except (TypeError, ValueError) as error:
            print(f'Reject timesheet failed: {error}')

    def approve_leave(self) -> None:
        try:
            leave_id = int(questionary.text('Employee Leave ID:').ask())
            approved_by = int(questionary.text('Approver User ID:').ask())
            result = self._employee_leaves.approve_leave(leave_id, approved_by)
            print('Leave approved.' if result else 'Leave not found.')
        except (TypeError, ValueError) as error:
            print(f'Approve leave failed: {error}')

    def reject_leave(self) -> None:
        try:
            leave_id = int(questionary.text('Employee Leave ID:').ask())
            approved_by = int(questionary.text('Approver User ID:').ask())
            result = self._employee_leaves.reject_leave(leave_id, approved_by)
            print('Leave rejected.' if result else 'Leave not found.')
        except (TypeError, ValueError) as error:
            print(f'Reject leave failed: {error}')

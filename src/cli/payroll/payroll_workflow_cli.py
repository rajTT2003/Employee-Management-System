from datetime import date
from decimal import Decimal

import questionary

from src.dto.payroll.PayslipAdjustments_dto import PayslipAdjustmentsCreateDTO
from src.dto.payroll.PayslipPayments_dto import PayslipPaymentsCreateDTO
from src.dto.payroll.PayslipApprovals_dto import PayslipApprovalsCreateDTO
from src.services.payroll.payrollRuns_service import PayrollRunsService
from src.services.payroll.payslips_service import PayslipsService
from src.services.payroll.payslipAdjustments_service import PayslipAdjustmentsService
from src.services.payroll.payslipPayments_service import PayslipPaymentsService
from src.services.payroll.payslipApprovals_service import PayslipApprovalsService


class PayrollWorkflowCLI:
    def __init__(
        self,
        runs_service: PayrollRunsService,
        payslips_service: PayslipsService,
        adjustments_service: PayslipAdjustmentsService,
        payments_service: PayslipPaymentsService,
        approvals_service: PayslipApprovalsService
    ):
        self._runs = runs_service
        self._payslips = payslips_service
        self._adjustments = adjustments_service
        self._payments = payments_service
        self._approvals = approvals_service

    def start_run(self) -> None:
        try:
            payroll_run_id = int(questionary.text('Payroll Run ID:').ask())
            print('Run started.' if self._runs.mark_processing(payroll_run_id) else 'Run not found.')
        except (TypeError, ValueError) as error:
            print(f'Start run failed: {error}')

    def complete_run(self) -> None:
        try:
            payroll_run_id = int(questionary.text('Payroll Run ID:').ask())
            print('Run completed.' if self._runs.mark_completed(payroll_run_id) else 'Run not found.')
        except (TypeError, ValueError) as error:
            print(f'Complete run failed: {error}')

    def approve_payslip(self) -> None:
        try:
            payslip_id = int(questionary.text('Payslip ID:').ask())
            print('Payslip approved.' if self._payslips.approve_payslip(payslip_id) else 'Payslip not found.')
        except (TypeError, ValueError) as error:
            print(f'Approve payslip failed: {error}')

    def finalize_payslip(self) -> None:
        try:
            payslip_id = int(questionary.text('Payslip ID:').ask())
            print('Payslip finalized.' if self._payslips.finalize_payslip(payslip_id) else 'Payslip not found.')
        except (TypeError, ValueError) as error:
            print(f'Finalize payslip failed: {error}')

    def void_payslip(self) -> None:
        try:
            payslip_id = int(questionary.text('Payslip ID:').ask())
            print('Payslip voided.' if self._payslips.void_payslip(payslip_id) else 'Payslip not found.')
        except (TypeError, ValueError) as error:
            print(f'Void payslip failed: {error}')

    def add_adjustment(self) -> None:
        try:
            dto = PayslipAdjustmentsCreateDTO(
                payslip_id=int(questionary.text('Payslip ID:').ask()),
                adjustment_type=questionary.select(
                    'Adjustment type:',
                    choices=['EARNING', 'DEDUCTION', 'CORRECTION']
                ).ask(),
                amount=Decimal(questionary.text('Amount:').ask()),
                reason=questionary.text('Reason:').ask(),
                created_by=int(questionary.text('Created by User ID:').ask())
            )
            result = self._adjustments.create_payslip_adjustments(dto)
            print(f'Adjustment created: {result}')
        except (TypeError, ValueError) as error:
            print(f'Add adjustment failed: {error}')

    def record_payment(self) -> None:
        try:
            dto = PayslipPaymentsCreateDTO(
                payslip_id=int(questionary.text('Payslip ID:').ask()),
                amount=Decimal(questionary.text('Amount:').ask()),
                payment_method=questionary.text('Payment method:').ask(),
                payment_reference=questionary.text('Payment reference (optional):').ask() or None,
                payment_date=date.fromisoformat(
                    questionary.text('Payment date (YYYY-MM-DD):').ask()
                ),
                status='PENDING'
            )
            result = self._payments.create_payslip_payments(dto)
            print(f'Payment created: {result}')
        except (TypeError, ValueError) as error:
            print(f'Record payment failed: {error}')

    def record_approval(self) -> None:
        try:
            dto = PayslipApprovalsCreateDTO(
                payslip_id=int(questionary.text('Payslip ID:').ask()),
                approved_by=int(questionary.text('Approved by User ID:').ask()),
                approval_status=questionary.select(
                    'Approval status:',
                    choices=['PENDING', 'APPROVED', 'REJECTED']
                ).ask(),
                approved_at=None,
                comments=questionary.text('Comments (optional):').ask() or None
            )
            result = self._approvals.create_payslip_approvals(dto)
            print(f'Approval record created: {result}')
        except (TypeError, ValueError) as error:
            print(f'Record approval failed: {error}')

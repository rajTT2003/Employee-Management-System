from typing import List, Optional

from src.services.validation import validate_record

from src.models.payroll.PayrollRuns import PayrollRuns
from src.repository.payroll.payrollRuns_repository import PayrollRunsRepository
from src.dto.payroll.PayrollRuns_dto import (
    PayrollRunsCreateDTO,
    PayrollRunsUpdateDTO,
    PayrollRunsResponseDTO
)


class PayrollRunsService:
    def __init__(self, repository: PayrollRunsRepository):
        self._repository = repository

    @staticmethod
    def _validate_payrollruns_data(dto: PayrollRunsCreateDTO) -> PayrollRuns:
        record = PayrollRuns(
            company_id=dto.company_id,
            period_id=dto.period_id,
            run_number=dto.run_number,
            run_type=dto.run_type
        )
        validate_record(record, required_fields=('company_id', 'period_id', 'run_number', 'run_type'), enums={'run_type': {'ADJUSTMENT', 'REGULAR', 'SUPPLEMENTARY'}, 'status': {'APPROVED', 'CANCELLED', 'COMPLETED', 'FAILED', 'FINALIZED', 'PENDING', 'PROCESSING'}}, lengths={'run_type': 30, 'status': 30}, minimums={'run_number': 0.0})
        return record

    def create_payroll_runs(self, dto: PayrollRunsCreateDTO) -> int:
        record = self._validate_payrollruns_data(dto)
        return self._repository.create(record)

    def mark_processing(self, payroll_run_id: int) -> bool:
        run = self._repository.get_by_id(payroll_run_id)
        if run is None:
            return False
        run.status = 'PROCESSING'
        return self._repository.update(run)

    def mark_completed(self, payroll_run_id: int) -> bool:
        run = self._repository.get_by_id(payroll_run_id)
        if run is None:
            return False
        run.status = 'COMPLETED'
        return self._repository.update(run)

    def mark_failed(self, payroll_run_id: int) -> bool:
        run = self._repository.get_by_id(payroll_run_id)
        if run is None:
            return False
        run.status = 'FAILED'
        return self._repository.update(run)
    def get_payroll_runs(self, record_id: int) -> Optional[PayrollRunsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return PayrollRunsResponseDTO.from_payroll_runs(record)
    def get_all_payroll_runs(self) -> List[PayrollRunsResponseDTO]:
        return [PayrollRunsResponseDTO.from_payroll_runs(record) for record in self._repository.get_all()]
    def update_payroll_runs(self, dto: PayrollRunsUpdateDTO) -> bool:
        record = PayrollRuns(
            payroll_run_id=dto.payroll_run_id,
            company_id=dto.company_id,
            period_id=dto.period_id,
            run_number=dto.run_number,
            run_type=dto.run_type,
            status=dto.status,
            started_at=dto.started_at,
            completed_at=dto.completed_at,
            processed_by=dto.processed_by
        )
        validate_record(record, required_fields=('company_id', 'period_id', 'run_number', 'run_type'), enums={'run_type': {'ADJUSTMENT', 'REGULAR', 'SUPPLEMENTARY'}, 'status': {'APPROVED', 'CANCELLED', 'COMPLETED', 'FAILED', 'FINALIZED', 'PENDING', 'PROCESSING'}}, lengths={'run_type': 30, 'status': 30}, minimums={'run_number': 0.0})
        return self._repository.update(record)

    def delete_payroll_runs(self, record_id: int) -> bool:
        return self._repository.delete(record_id)

from typing import List, Optional

from src.services.validation import validate_record

from src.models.hr.EmployeeDocuments import EmployeeDocuments
from src.repository.hr.employeeDocuments_repository import EmployeeDocumentsRepository
from src.dto.hr.EmployeeDocuments_dto import (
    EmployeeDocumentsCreateDTO,
    EmployeeDocumentsUpdateDTO,
    EmployeeDocumentsResponseDTO
)


class EmployeeDocumentsService:
    def __init__(self, repository: EmployeeDocumentsRepository):
        self._repository = repository

    @staticmethod
    def _validate_employeedocuments_data(dto: EmployeeDocumentsCreateDTO) -> EmployeeDocuments:
        record = EmployeeDocuments(
            employee_id=dto.employee_id,
            document_type=dto.document_type,
            file_reference=dto.file_reference
        )
        validate_record(record, required_fields=('employee_id', 'document_type', 'file_reference'), lengths={'document_type': 75, 'file_reference': 500})
        return record

    def create_employee_documents(self, dto: EmployeeDocumentsCreateDTO) -> int:
        record = self._validate_employeedocuments_data(dto)
        return self._repository.create(record)
    def get_employee_documents(self, record_id: int) -> Optional[EmployeeDocumentsResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return EmployeeDocumentsResponseDTO.from_employee_documents(record)
    def get_all_employee_documents(self) -> List[EmployeeDocumentsResponseDTO]:
        return [EmployeeDocumentsResponseDTO.from_employee_documents(record) for record in self._repository.get_all()]
    def update_employee_documents(self, dto: EmployeeDocumentsUpdateDTO) -> bool:
        record = EmployeeDocuments(
            document_id=dto.document_id,
            employee_id=dto.employee_id,
            document_type=dto.document_type,
            file_reference=dto.file_reference,
            uploaded_at=dto.uploaded_at
        )
        validate_record(record, required_fields=('employee_id', 'document_type', 'file_reference'), lengths={'document_type': 75, 'file_reference': 500})
        return self._repository.update(record)

    def delete_employee_documents(self, record_id: int) -> bool:
        return self._repository.delete(record_id)

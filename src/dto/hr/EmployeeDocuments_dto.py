from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.hr.EmployeeDocuments import EmployeeDocuments

@dataclass(frozen=True)
class EmployeeDocumentsCreateDTO:
    employee_id: int
    document_type: str
    file_reference: str

@dataclass(frozen=True)
class EmployeeDocumentsUpdateDTO:
    document_id: int
    employee_id: int
    document_type: str
    file_reference: str
    uploaded_at: Optional[datetime]

@dataclass(frozen=True)
class EmployeeDocumentsResponseDTO:
    document_id: int
    employee_id: int
    document_type: str
    file_reference: str
    uploaded_at: Optional[datetime]
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_employee_documents(cls, document: EmployeeDocuments) -> 'EmployeeDocumentsResponseDTO':
        if document.document_id is None:
            raise ValueError('Cannot create a response DTO without an employee document ID')
        return cls(document.document_id, document.employee_id, document.document_type, document.file_reference, document.uploaded_at, document.created_at, document.updated_at)

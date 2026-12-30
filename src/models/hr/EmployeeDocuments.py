from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class EmployeeDocuments:
    employee_id: int
    document_type: str
    file_reference: str
    document_id: Optional[int] = None
    uploaded_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

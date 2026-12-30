from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class DeductionTypes:
    company_id: int
    deduction_name: str
    calculation_type: str
    deduction_type_id: Optional[int] = None
    is_pre_tax: bool = False
    is_active: bool = True
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def display_info(self) -> str:
        return f'Deduction: {self.deduction_name}'

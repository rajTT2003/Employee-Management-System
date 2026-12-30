from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from src.models.core.Branches import Branches

@dataclass(frozen=True)
class BranchesCreateDTO:
    company_id: int
    branch_name: str
    address_id: Optional[int] = None
    is_active: bool = True

@dataclass(frozen=True)
class BranchesUpdateDTO:
    branch_id: int
    company_id: int
    address_id: Optional[int]
    branch_name: str
    is_active: bool

@dataclass(frozen=True)
class BranchesResponseDTO:
    branch_id: int
    company_id: int
    address_id: Optional[int]
    branch_name: str
    is_active: bool
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    @classmethod
    def from_branches(cls, branch: Branches) -> 'BranchesResponseDTO':
        if branch.branch_id is None:
            raise ValueError('Cannot create a response DTO without a branch ID')
        return cls(branch.branch_id, branch.company_id, branch.address_id, branch.branch_name, branch.is_active, branch.created_at, branch.updated_at)

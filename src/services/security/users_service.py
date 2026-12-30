from typing import List, Optional
import bcrypt
from src.services.validation import validate_record

from src.models.security.Users import Users
from src.repository.security.users_repository import UsersRepository
from src.dto.security.Users_dto import (
    UsersCreateDTO,
    UsersUpdateDTO,
    UsersResponseDTO
)


class UsersService:
    def __init__(self, repository: UsersRepository):
        self._repository = repository


    @staticmethod
    def _validate_users_data(dto: UsersCreateDTO) -> Users:
        record = Users(
            email=dto.email,
            password_hash=dto.password_hash
        )
        validate_record(record, required_fields=('email', 'password_hash'), lengths={'email': 150, 'password_hash': 500})
        return record


    @staticmethod
    def _hash_passwrod(plain_password: str) -> str:
        if not plain_password or len(plain_password) < 8:
            raise ValueError('Password must be at least 8 characters long')
        hashed = bcrypt.hashpw(plain_password.encode('utf-8'), bcrypt.gensalt())
        return hashed.decode('utf-8')


    @staticmethod
    def _verify_password(plain_password: str, password_hash: str) -> bool:
        return bcrypt.checkpw(
            plain_password.encode('utf-8'),
            password_hash.encode('utf-8'),
        )


    def register_user(self, email: str, plain_password: str) -> int:
        normalized_email =  email.strip().lower()

        if self._repository.get_by_email(normalized_email) is not None:
            raise ValueError('An account with this email already exists.')

        password_hash =  self._hash_passwrod(plain_password)
        dto =  UsersCreateDTO(email=normalized_email, password_hash=password_hash)

        record = Users(email=dto.email, password_hash=dto.password_hash)
        validate_record( record, required_fields=('email', 'password_hash'), lengths={'email':150, 'password_hash': 500})

        return self._repository.create(record)


    def login(self, email: str, plain_password: str) -> UsersResponseDTO:
        normalized_email = email.strip().lower()

        user = self._repository.get_by_email(normalized_email)

        if user is None or not self._verify_password(plain_password, user.password_hash):
            raise ValueError('Invalid email or password.')

        if not user.is_active:
            raise ValueError('This account is inactive')

        return UsersResponseDTO.from_users(user)

    def reset_password(self, user_id: int, plain_password: str) -> bool:
        if not plain_password or len(plain_password) < 8:
            raise ValueError('Password must be at least 8 characters long')

        user = self._repository.get_by_id(user_id)
        if user is None:
            return False

        password_hash = self._hash_passwrod(plain_password)
        record = Users(
            user_id=user_id,
            email=user.email,
            password_hash=password_hash,
            is_active=user.is_active
        )
        validate_record(
            record,
            required_fields=('email', 'password_hash'),
            lengths={'email': 150, 'password_hash': 500}
        )
        return self._repository.update(record)

    def set_active(self, user_id: int, is_active: bool) -> bool:
        user = self._repository.get_by_id(user_id)
        if user is None:
            return False

        record = Users(
            user_id=user_id,
            email=user.email,
            password_hash=user.password_hash,
            is_active=is_active
        )
        return self._repository.update(record)
    

    def create_users(self, dto: UsersCreateDTO) -> int:
        record = self._validate_users_data(dto)
        return self._repository.create(record)

    
    def get_users(self, record_id: int) -> Optional[UsersResponseDTO]:
        record = self._repository.get_by_id(record_id)
        if record is None:
            return None
        return UsersResponseDTO.from_users(record)

    
    def get_all_users(self) -> List[UsersResponseDTO]:
        return [UsersResponseDTO.from_users(record) for record in self._repository.get_all()]
    
    
    def update_users(self, dto: UsersUpdateDTO) -> bool:
        existing = self._repository.get_by_id(dto.user_id)
        if existing is None:
            return False

        record = Users(
            user_id=dto.user_id,
            email=dto.email,
            is_active=dto.is_active,
            password_hash=existing.password_hash
        )
        validate_record(record, required_fields=('email',), lengths={'email': 150, 'password_hash': 500})
        return self._repository.update(record)


    def delete_users(self, record_id: int) -> bool:
        return self._repository.delete(record_id)

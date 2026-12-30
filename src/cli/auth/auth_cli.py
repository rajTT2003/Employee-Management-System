import questionary
from src.services.security.users_service import UsersService
from src.dto.security.Users_dto import (UsersCreateDTO, UsersUpdateDTO, UsersResponseDTO)
from typing import Callable, Optional

class AuthCLI:

    def __init__(self, user_service: UsersService, on_login_success: Callable[[UsersResponseDTO], None] = None):
        self._service = user_service
        self._on_login_success = on_login_success

    def handle_user_login(self) -> Optional[UsersResponseDTO]:
        print('-----Enter Credentials----')
        try:
            email = questionary.text('Email Address:').ask()
            password = questionary.password('Password:').ask()

            if None in (email, password):
                print('Cancelled')
                return None

            user_dto = self._service.login(email=email, plain_password=password)
            print(f'Welcome back, {user_dto.email}!')
            
            if self._on_login_success is not None:
                self._on_login_success(user_dto)

            return user_dto
            
        except ValueError as e:
            print (f'Login Failed {e}')
            return None


    def handle_user_register(self) -> None:
        print('-----Register New User-----')
        try:
            email = questionary.text("Email Address:").ask()
            password = questionary.password("Password (min 8 chars):").ask()
            confirm = questionary.password("Confirm Password:").ask()

            if None in (email, password, confirm):
                print("Cancelled.")
                return

            if password != confirm:
                print("Registration Failed: Passwords do not match.")
                return

            new_id = self._service.register_user(email=email, plain_password=password)
            print(f"Account created! User ID: {new_id}. You can now log in.")

        except ValueError as e:
            print(f"Registration Failed: {e}")
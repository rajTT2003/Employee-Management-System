import os
from dotenv import load_dotenv
from pathlib import Path
from dataclasses import dataclass
import logging

env_path = Path(__file__).resolve().parent.parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

@dataclass(frozen=True)
class Settings:

    # Application settings
    APP_NAME: str = ' Employee Managment System'

    ENVIRONMENT: str = os.getenv('ENVIRONMENT')

    DEBUG: bool = os.getenv('DEBUG')

    # Database settings
    DB_DRIVER: str = os.getenv('DB_DRIVER')

    DB_SERVER: str = os.getenv('DB_SERVER')

    DB_NAME: str = os.getenv('DB_NAME')

    DB_TRUST_CONNECTION: bool = os.getenv('DB_TRUST_CONNECTION')

    DB_TRUST_SERVER_CERTIFICATE: bool = os.getenv('DB_TRUST_CERTIFICATE')

    DB_ENCRYPT: bool = os.getenv('DB_ENCRYPT')

    DB_TIMEOUT: int = 5

    # Logging settings
    LOG_LEVEL: int = logging.INFO

    LOG_FILE: str = 'employee_management.log'





settings: Settings = Settings()


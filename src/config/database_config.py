from src.config.settings import settings


class DatabaseConfig:
    DRIVER: str = settings.DB_DRIVER
    SERVER: str = settings.DB_SERVER
    DATABASE_NAME: str = settings.DB_NAME
    TRUST_CERTIFICATE: bool = settings.DB_TRUST_SERVER_CERTIFICATE
    TRUST_CONNECTION: bool = settings.DB_TRUST_CONNECTION
    ENCRYPT: bool = settings.DB_ENCRYPT

    @classmethod
    def connection_string(cls) -> str:
        if not cls.DRIVER:
            raise ValueError("Driver not configured")

        if not cls.SERVER:
            raise ValueError("Database server not configured")

        if not cls.DATABASE_NAME:
            raise ValueError("Database name not configured")

        if cls.TRUST_CERTIFICATE is None:
            raise ValueError("Trust Certificate not configured")

        if cls.TRUST_CONNECTION is None:
            raise ValueError("Trust connection not configured")

        if cls.ENCRYPT is None:
            raise ValueError("Database Encryption not configured")

        return (
            f"DRIVER={cls.DRIVER};"
            f"SERVER={cls.SERVER};"
            f"DATABASE={cls.DATABASE_NAME};"
            f"Trusted_Connection={'yes' if cls.TRUST_CONNECTION else 'no'};"
            f"Encrypt={'yes' if cls.ENCRYPT else 'no'};"
            f"TrustServerCertificate={'yes' if cls.TRUST_CERTIFICATE else 'no'};"
        )


    @classmethod
    def master_connection_string(cls) -> str:
        if not cls.DRIVER:
            raise ValueError("Driver not configured")

        if not cls.SERVER:
            raise ValueError("Database server not configured")

        if cls.TRUST_CERTIFICATE is None:
            raise ValueError("Trust Certificate not configured")

        if cls.TRUST_CONNECTION is None:
            raise ValueError("Trust connection not configured")

        if cls.ENCRYPT is None:
            raise ValueError("Database Encryption not configured")

        return (
            f"DRIVER={cls.DRIVER};"
            f"SERVER={cls.SERVER};"
            f"DATABASE=master;"
            f"Trusted_Connection={'yes' if cls.TRUST_CONNECTION else 'no'};"
            f"Encrypt={'yes' if cls.ENCRYPT else 'no'};"
            f"TrustServerCertificate={'yes' if cls.TRUST_CERTIFICATE else 'no'};"
        )
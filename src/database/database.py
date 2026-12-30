import pyodbc
from contextlib import contextmanager
from src.config.database_config import DatabaseConfig


class Database:

    def __init__(self):
        self._connection_string = DatabaseConfig.connection_string()
        self._master_connection_string = DatabaseConfig.master_connection_string()


    @contextmanager
    def connection(self, auto_commit: bool = True):
        connection = None
        try:

            connection = pyodbc.connect(
                self._connection_string,
                timeout=5
            )

            yield connection

            if auto_commit:
                connection.commit()

        except pyodbc.Error as error:
            if connection is not None:
                connection.rollback()
            raise

        except Exception:
            if connection is not None:
                connection.rollback()
            raise

        finally:
            if connection is not None:
                connection.close()



    @contextmanager
    def master_connection(self):
        connection = None

        try:
            connection = pyodbc.connect(
                self._master_connection_string,
                timeout=5,
                autocommit=True
            )

            yield connection

        finally:
            if connection is not None:
                connection.close()


    def test_connection(self):
        with self.connection() as connection:
            cursor =  connection.cursor()
            try:

                cursor.execute(
                    'SELECT @@SERVERNAME, DB_NAME()'
                )
                result = cursor.fetchone()

                print('Database connection successful!')
                print(f'Server: {result[0]}')
                print(f'Database: {result[1]}')

            finally:
                cursor.close()

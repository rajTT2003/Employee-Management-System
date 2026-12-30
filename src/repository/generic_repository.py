from typing import Generic, TypeVar, Iterator, Any
from contextlib import contextmanager

from src.database.database import Database

T = TypeVar('T')
ID = TypeVar('ID')

class GenericRepository(Generic[T, ID]):

    def __init__(self, database: Database, connection: Any = None):
        self._database = database
        self._connection = connection


    @contextmanager
    def _connection_scope(self) -> Iterator[Any]:

        if self._connection is not None:
            yield self._connection
        else:
            with self._database.connection() as connection:
                yield connection


    @contextmanager
    def _cursor(self) -> Iterator[Any]:

        with self._connection_scope() as connection:

            cursor = connection.cursor()

            try:
                yield cursor

            finally:
                cursor.close()
        
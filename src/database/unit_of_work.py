from typing import Optional, Type
from types import TracebackType
from src.database.database import Database


class UnitOfWork:
    def __init__(self, database: Database):
        self._database = database
        self._connection_context = None
        self._connection = None
        self._committed = False
        self._active = False

        # self.employees: Optional[] = None


    def __enter__(self):

        if self._active:
            raise RuntimeError(
                'UnitOfWork is already active.'
            )

        self._connection_context = self._database.connection(
            auto_commit=False
        )

        try:
            self._connection = self._connection_context.__enter__()
            self._active = True
            self._committed = False


            return self

        except Exception:

            if self._connection_context is not None:
                self._connection_context.__exit__(
                    None,
                    None,
                    None
                )

            self._connection_context = None
            self._connection_context = None

            raise


    def commit(self):
        self._ensure_active()
        self._committed = True


    def rollback(self):
        self._ensure_active()
        self._connection.rollback()
        self._committed = False


    def _ensure_active(self):
        if not self._active or self._connection is None:
            raise RuntimeError(
                'UnitOfWork is not active.'
                'Use it inside a with statement'
            )

    def __exit__(self, 
                 exc_type: Optional[Type[BaseException]], 
                 exc_value: Optional[BaseException], 
                 traceback: Optional[TracebackType]):

        try:
            if exc_type is not None:

                # An exception occurred.
                # The Database context manager will rollback.
                return self._connection_context.__exit__(
                    exc_type,
                    exc_value,
                    traceback
                )

            if self._committed:
                try:
                    self._connection.commit()

                except Exception as error:
                    self._connection_context.__exit__(
                        type(error),
                        error,
                        error.__traceback__
                    )

                    raise

            else:

                # No explicit commit means no changes are saved.
                self._connection.rollback()


                self._connection.rollback(
                    None,
                    None,
                    None
                )

        finally:

            self._connection_context = None
            self._connection = None
            self.employees = None
            self._committed = False
            self._active = False



            


from dataclasses import fields, asdict, MISSING
from datetime import date, datetime
from decimal import Decimal
from types import UnionType
from typing import Any, get_args, get_origin, get_type_hints, Union

import questionary


class EntityCLI:
    def __init__(self, entity_name: str, service: Any, create_dto: type, update_dto: type, session: Any = None):
        self.entity_name = entity_name
        self._service = service
        self._create_dto = create_dto
        self._update_dto = update_dto
        self._session = session
        self._create_method = self._find_method('create_')
        self._get_all_method = self._find_method('get_all_')
        self._get_method = self._find_method('get_', exclude=('get_all_',))
        self._update_method = self._find_method('update_')
        self._delete_method = self._find_method('delete_')

    def _find_method(self, prefix: str, exclude: tuple[str, ...] = ()) -> Any:
        for name, method in vars(type(self._service)).items():
            if name.startswith(prefix) and not any(name.startswith(item) for item in exclude):
                return getattr(self._service, name)
        raise AttributeError(f'Service has no method starting with {prefix}')

    @staticmethod
    def _unwrap_optional(annotation: Any) -> tuple[Any, bool]:
        origin = get_origin(annotation)
        if origin in (Union, UnionType):
            arguments = get_args(annotation)
            non_none = [argument for argument in arguments if argument is not type(None)]
            return (non_none[0] if non_none else annotation), type(None) in arguments
        return annotation, False

    @staticmethod
    def _parse_value(value: str, annotation: Any) -> Any:
        annotation, _ = EntityCLI._unwrap_optional(annotation)
        value = value.strip()

        if annotation is bool:
            return value.lower() in ('1', 'true', 'yes', 'y')
        if annotation is int:
            return int(value)
        if annotation is float:
            return float(value)
        if annotation is Decimal:
            return Decimal(value)
        if annotation is date:
            return date.fromisoformat(value)
        if annotation is datetime:
            return datetime.fromisoformat(value)
        return value

    def _prompt_fields(self, dto_type: type) -> dict[str, Any]:
        hints = get_type_hints(dto_type)
        values: dict[str, Any] = {}

        for field in fields(dto_type):
            annotation = hints.get(field.name, field.type)
            annotation, optional = self._unwrap_optional(annotation)
            prompt = f'{field.name.replace("_", " ").title()}:'

            if annotation is bool:
                default = (
                    bool(field.default)
                    if field.default is not MISSING
                    else False
                )
                value = questionary.confirm(prompt, default=default).ask()
            else:
                value = questionary.text(prompt).ask()
                if value is None:
                    raise KeyboardInterrupt
                if value == '' and optional:
                    value = None
                elif value == '' and field.default is not MISSING:
                    value = field.default
                elif value == '':
                    raise ValueError(f'{field.name} is required.')
                else:
                    value = self._parse_value(value, annotation)

            values[field.name] = value

        return values

    def handle_create(self) -> None:
        try:
            values = self._prompt_fields(self._create_dto)
            result = self._create_method(**values)
            print(f'{self.entity_name} created. ID: {result}')
        except (KeyboardInterrupt, EOFError):
            print('Cancelled.')
        except (TypeError, ValueError) as error:
            print(f'Create failed: {error}')

    def handle_list(self) -> None:
        try:
            records = self._get_all_method()
            if self._session is not None and self._session.company_id:
                records = [
                    record
                    for record in records
                    if getattr(record, 'company_id', self._session.company_id) == self._session.company_id
                ]
            if not records:
                print(f'No {self.entity_name} records found.')
                return
            for record in records:
                print(asdict(record))
        except (TypeError, ValueError) as error:
            print(f'List failed: {error}')

    def handle_get(self) -> None:
        try:
            record_id = int(questionary.text(f'{self.entity_name} ID:').ask())
            record = self._get_method(record_id)
            print(asdict(record) if record is not None else 'Record not found.')
        except (TypeError, ValueError) as error:
            print(f'Lookup failed: {error}')

    def handle_update(self) -> None:
        try:
            values = self._prompt_fields(self._update_dto)
            result = self._update_method(**values)
            print('Updated.' if result else 'Record not found.')
        except (KeyboardInterrupt, EOFError):
            print('Cancelled.')
        except (TypeError, ValueError) as error:
            print(f'Update failed: {error}')

    def handle_delete(self) -> None:
        try:
            record_id = int(questionary.text(f'{self.entity_name} ID:').ask())
            result = self._delete_method(record_id)
            print('Deleted.' if result else 'Record not found.')
        except (TypeError, ValueError) as error:
            print(f'Delete failed: {error}')

from datetime import date, datetime
from decimal import Decimal
from typing import Any, get_args, get_type_hints


def validate_record(
    record: Any,
    *,
    required_fields: tuple[str, ...] = (),
    enums: dict[str, set[str]] | None = None,
    lengths: dict[str, int] | None = None,
    minimums: dict[str, int | float | Decimal] | None = None,
    maximums: dict[str, int | float | Decimal] | None = None,
    date_orders: tuple[tuple[str, str], ...] = ()
) -> None:
    enums = enums or {}
    lengths = lengths or {}
    minimums = minimums or {}
    maximums = maximums or {}
    hints = get_type_hints(type(record))

    for field_name in required_fields:
        if getattr(record, field_name) is None:
            raise ValueError(f'{field_name} is required.')

    for field_name, value in vars(record).items():
        if value is None:
            continue

        annotation = hints.get(field_name)
        if annotation is None:
            continue

        expected = get_args(annotation)
        expected_type = expected[0] if expected and type(None) in expected else annotation

        if expected_type is bool:
            valid = isinstance(value, bool)
        elif expected_type is int:
            valid = isinstance(value, int) and not isinstance(value, bool)
        elif expected_type is float:
            valid = isinstance(value, (int, float)) and not isinstance(value, bool)
        elif expected_type is Decimal:
            valid = isinstance(value, Decimal)
        elif expected_type is date:
            valid = isinstance(value, date) and not isinstance(value, datetime)
        elif expected_type is datetime:
            valid = isinstance(value, datetime)
        elif expected_type is str:
            valid = isinstance(value, str)
        else:
            valid = True

        if not valid:
            raise ValueError(f'Invalid type for {field_name}.')

        if field_name in enums:
            normalized = value.upper() if isinstance(value, str) else value
            allowed = enums[field_name]
            if normalized not in allowed:
                raise ValueError(
                    f'Invalid {field_name}. Must be one of: '
                    f'{", ".join(sorted(allowed))}.'
                )

        if field_name in lengths and isinstance(value, str):
            if len(value) > lengths[field_name]:
                raise ValueError(
                    f'{field_name} cannot exceed {lengths[field_name]} characters.'
                )

        if field_name in minimums:
            if value < minimums[field_name]:
                raise ValueError(f'{field_name} is below the minimum allowed value.')

        if field_name in maximums:
            if value > maximums[field_name]:
                raise ValueError(f'{field_name} exceeds the maximum allowed value.')

    for start_field, end_field in date_orders:
        start = getattr(record, start_field)
        end = getattr(record, end_field)
        if start is not None and end is not None and end < start:
            raise ValueError(f'{end_field} cannot be before {start_field}.')

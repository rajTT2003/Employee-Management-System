import importlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from src.cli.shared.entity_cli import EntityCLI
from src.database.database import Database
from src.cli.session import SessionManager


@dataclass(frozen=True)
class EntityDefinition:
    schema: str
    model_name: str
    module_name: str


class AppContext:
    def __init__(self, database: Database, session: SessionManager):
        self.database = database
        self.session = session
        self.handlers: dict[str, dict[str, EntityCLI]] = {}
        self._build()

    @staticmethod
    def _find_class(module: Any, suffix: str) -> type:
        matches = [
            value
            for value in vars(module).values()
            if isinstance(value, type)
            and value.__module__ == module.__name__
            and value.__name__.endswith(suffix)
        ]
        if len(matches) != 1:
            raise RuntimeError(f'Expected one {suffix} class in {module.__name__}')
        return matches[0]

    @staticmethod
    def _find_dto(module: Any, suffix: str) -> type:
        matches = [
            value
            for value in vars(module).values()
            if isinstance(value, type)
            and value.__module__ == module.__name__
            and value.__name__.endswith(suffix)
        ]
        if len(matches) != 1:
            raise RuntimeError(f'Expected one {suffix} DTO in {module.__name__}')
        return matches[0]

    @staticmethod
    def _model_name(repository_module: Any) -> str:
        source = repository_module.__file__
        text = Path(source).read_text(encoding='utf-8')
        match = re.search(r'^from src\.models\.[^.]+\.[A-Za-z0-9_]+ import ([A-Za-z0-9_]+)', text, re.M)
        if not match:
            raise RuntimeError(f'Cannot determine model for {repository_module.__name__}')
        return match.group(1)

    def _build(self) -> None:
        repository_root = Path(__file__).parents[1] / 'repository'

        for schema_directory in sorted(
            path
            for path in repository_root.iterdir()
            if path.is_dir() and not path.name.startswith('__')
        ):
            schema = schema_directory.name
            self.handlers[schema] = {}

            for repository_file in sorted(schema_directory.glob('*_repository.py')):
                if repository_file.name == 'authorization_repository.py':
                    continue
                repository_module_name = f'src.repository.{schema}.{repository_file.stem}'
                repository_module = importlib.import_module(repository_module_name)

                model_name = self._model_name(repository_module)
                repository_class = self._find_class(repository_module, 'Repository')
                repository = repository_class(self.database)

                service_module_name = f'src.services.{schema}.{repository_file.stem.replace("_repository", "_service")}'
                service_module = importlib.import_module(service_module_name)
                service_class = self._find_class(service_module, 'Service')
                service = service_class(repository)

                dto_module_name = f'src.dto.{schema}.{model_name}_dto'
                dto_module = importlib.import_module(dto_module_name)

                create_dto = self._find_dto(dto_module, 'CreateDTO')
                update_dto = self._find_dto(dto_module, 'UpdateDTO')

                entity_name = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', model_name)
                self.handlers[schema][model_name] = EntityCLI(
                    entity_name,
                    service,
                    create_dto,
                    update_dto,
                    self.session
                )

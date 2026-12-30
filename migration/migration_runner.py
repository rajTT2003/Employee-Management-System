import argparse
import hashlib
import re

from pathlib import Path

from src.database.database import Database
from src.database.database import DatabaseConfig

class MigrationRunner:

    def __init__(self):
        self.database = Database()

        self.migrations_directory = (
            Path(__file__).parent / 'versions'
        )




    # Create Migration History Table
    def ensure_migration_table(self):
        sql = '''
        IF OBJECT_ID(
            'dbo.SchemaMigrations',
            'U'
        ) IS NULL
        BEGIN
            CREATE TABLE dbo.SchemaMigrations (
                Version VARCHAR(20) PRIMARY KEY,
                Name VARCHAR(255) NOT NULL,
                Checksum VARCHAR(64) NOT NULL,
                AppliedAt DATETIME2 NOT NULL
                    DEFAULT SYSUTCDATETIME()
            );
        END;
    '''
        with self.database.connection() as connection:
            cursor = connection.cursor()

            try:
                cursor.execute(sql)

            finally:
                cursor.close()

    # Discover migration files

    def get_migration_files(self) -> list:

        migration_files = []

        for file_path in self.migrations_directory.glob('*.sql'):

            match = re.match(
                r'^(\d+)_(.+)\.sql$',
                file_path.name
            )

            if match is None:
                raise ValueError(
                    f'Invalid migration filename: {file_path.name}'
                )

            version = match.group(1)
            name = match.group(2)

            migration_files.append({
                'version': version,
                'name': name,
                'path': file_path
            })

        migration_files.sort(
            key=lambda migration: int(migration['version'])
        )

        versions = [
            migration['version'] for migration in migration_files
        ]

        if len(versions) != len(set(versions)):
            raise ValueError(
                'Duplicate migration version detected.'
            )

        return migration_files


    
    def read_migration(self, file_path):
        content = file_path.read_text(encoding="utf-8-sig")

        # Split the file into individual lines.
        lines = content.splitlines()

        # Find the UP and DOWN section markers.
        up_positions = [
            index for index, line in enumerate(lines)
            if line.strip().upper() == "-- UP"
        ]

        down_positions = [
            index for index, line in enumerate(lines)
            if line.strip().upper() == "-- DOWN"
        ]

        # Validate the migration structure.
        if len(up_positions) != 1 or len(down_positions) != 1:
            raise ValueError(
                f"Invalid migration format: {file_path.name}. "
                f"Found {len(up_positions)} UP markers and "
                f"{len(down_positions)} DOWN markers."
            )

        up_position = up_positions[0]
        down_position = down_positions[0]

        if up_position >= down_position:
            raise ValueError(
                f"UP section must appear before DOWN section: {file_path.name}"
            )

        # Extract SQL from each section.
        up_sql = "\n".join(
            lines[up_position + 1:down_position]
        ).strip()

        down_sql = "\n".join(
            lines[down_position + 1:]
        ).strip()

        if not up_sql:
            raise ValueError(
                f"Migration UP section cannot be empty: {file_path.name}"
            )

        # Calculate migration checksum.
        checksum = hashlib.sha256(
            content.encode("utf-8")
        ).hexdigest()

        return up_sql, down_sql, checksum

    # Get applied migrations
    def get_applied_migrations(self):

        sql = """
        SELECT Version, Name, Checksum
        FROM dbo.SchemaMigrations
        ORDER BY Version;
        """

        with self.database.connection() as connection:

            cursor = connection.cursor()

            try:
                cursor.execute(sql)

                rows = cursor.fetchall()

                return {
                    row[0]: {
                        "name": row[1],
                        "checksum": row[2]
                    }
                    for row in rows
                }

            finally:
                cursor.close()


    # Establish Baseline
    def baseline(self):

        self.ensure_migration_table()

        with self.database.connection() as connection:

            cursor = connection.cursor()

            try:
                # cursor.execute("""
                #     IF OBJECT_ID(
                #         'hr.Employees',
                #         'U'
                #     ) IS NULL
                #     BEGIN
                #         THROW 50001,
                #         'Existing Employees table was not found.',
                #         1;
                #     END;
                # """)

                # cursor.execute("""
                #     IF EXISTS (
                #         SELECT 1
                #         FROM dbo.SchemaMigrations
                #     )
                #     BEGIN
                #         THROW 50002,
                #         'Migration history already exists.',
                #         1;
                #     END;
                # """)

                # cursor.execute("""
                #     INSERT INTO dbo.SchemaMigrations
                #         (Version, Name, Checksum)
                #     VALUES
                #         ('000', 'baseline_existing_schema', 'BASELINE');
                # """)

                # print("Database baseline established.")
                ...

            finally:
                cursor.close()


    # Apply Pending Migration
    def upgrade(self):

        
        self.ensure_migration_table()

        applied_migrations = self.get_applied_migrations()

        migration_files = self.get_migration_files()

        for migration in migration_files:

            version = migration["version"]
            name = migration["name"]
            file_path = migration["path"]

            up_sql, down_sql, checksum = (
                self.read_migration(file_path)
            )

            if version in applied_migrations:

                existing_checksum = (
                    applied_migrations[version]["checksum"]
                )

                if existing_checksum != checksum:
                    raise RuntimeError(
                        f"Migration {version} was modified "
                        "after being applied."
                    )

                print(f"Skipping migration {version}: already applied.")

                continue

            with self.database.connection() as connection:

                cursor = connection.cursor()

                try:
                    cursor.execute(up_sql)

                    cursor.execute(
                        """
                        INSERT INTO dbo.SchemaMigrations
                            (Version, Name, Checksum)
                        VALUES (?, ?, ?);
                        """,
                        version,
                        name,
                        checksum
                    )

                    print(f"Applied migration {version}: {name}")

                finally:
                    cursor.close()

        print("Migration process completed.")


    # Rollback Latest Migration
    def downgrade(self):

        self.ensure_migration_table()

        applied_migrations = self.get_applied_migrations()

        if not applied_migrations:
            print("No migrations have been applied.")
            return

        latest_version = max(
            applied_migrations.keys(),
            key=int
        )

        if latest_version == "000":
            print(
                "Cannot roll back the baseline. "
                "It represents the existing database."
            )
            return

        migration_files = self.get_migration_files()

        migration = next(
            (
                item for item in migration_files
                if item["version"] == latest_version
            ),
            None
        )

        if migration is None:
            raise FileNotFoundError(
                f"Migration file for version {latest_version} "
                "was not found."
            )

        up_sql, down_sql, checksum = (
            self.read_migration(migration["path"])
        )

        if checksum != applied_migrations[latest_version]["checksum"]:
            raise RuntimeError(
                f"Migration {latest_version} was modified "
                "after being applied."
            )

        with self.database.connection() as connection:

            cursor = connection.cursor()

            try:
                cursor.execute(down_sql)

                cursor.execute(
                    """
                    DELETE FROM dbo.SchemaMigrations
                    WHERE Version = ?;
                    """,
                    latest_version
                )

                print(
                    f"Rolled back migration {latest_version}."
                )

            finally:
                cursor.close()


    # Display Migration Status
    def status(self):

        self.ensure_migration_table()

        applied = self.get_applied_migrations()

        migration_files = self.get_migration_files()

        print("\nMIGRATION STATUS")
        print("-" * 60)

        for migration in migration_files:

            version = migration["version"]
            name = migration["name"]

            if version in applied:

                print(f"[APPLIED] {version} - {name}")

            else:

                print(f"[PENDING] {version} - {name}")

        print("-" * 60)



# CLI

def main():

        parser = argparse.ArgumentParser(
            description="SQL Server Database Migration Manager"
        )

        parser.add_argument(
            "command",
            choices=["baseline", "upgrade", "downgrade", "status"]
        )

        args = parser.parse_args()

        runner = MigrationRunner()

        if args.command == "baseline":
            runner.baseline()

        elif args.command == "upgrade":
            runner.upgrade()

        elif args.command == "downgrade":
            runner.downgrade()

        elif args.command == "status":
            runner.status()


if __name__ == "__main__":
    main()

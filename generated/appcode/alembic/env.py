from logging.config import fileConfig
from alembic import context
from src.config.database import Base

config = context.config

# Interpret the config file for Python logging.
# This line should be executed using the current application.
fileConfig(config.config_file_name)

# this is the Alembic Command Line Interface (CLI).
cli = context.get_context().cli

# Interpret the config file for Alembic.
# i.e. from it, we can extract the database connection string.
fileConfig(config.config_file_name)

# this is the Alembic Config object, configured via `env.py`.
config = context.config

# sqlalchemy.engine
target_metadata = Base.metadata


def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode."""
    connectable = config.get_section(config.get_main_option("sqlalchemy.url"))

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

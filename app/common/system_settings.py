from datetime import datetime
import pandas as pd
from sqlalchemy import text
from app.common.database import engine


def initialize_system_settings_table() -> None:
    query = """
    CREATE TABLE IF NOT EXISTS system_settings (
        id SERIAL PRIMARY KEY,
        setting_key VARCHAR(150) NOT NULL UNIQUE,
        setting_value TEXT NOT NULL,
        setting_type VARCHAR(50) NOT NULL,
        description TEXT NULL,
        updated_at TIMESTAMP NOT NULL
    );
    """

    with engine.begin() as connection:
        connection.execute(text(query))


def seed_default_settings() -> None:
    initialize_system_settings_table()

    settings = [
        {
            "setting_key": "default_extract_limit",
            "setting_value": "1000",
            "setting_type": "integer",
            "description": "Default number of Stack Overflow tag records extracted from BigQuery."
        },
        {
            "setting_key": "top_tags_display_limit",
            "setting_value": "20",
            "setting_type": "integer",
            "description": "Default number of tags displayed in Technology Trends."
        },
        {
            "setting_key": "comparator_tag_limit",
            "setting_value": "300",
            "setting_type": "integer",
            "description": "Maximum number of available tags loaded in Technology Comparator."
        },
        {
            "setting_key": "project_mode",
            "setting_value": "local",
            "setting_type": "string",
            "description": "Current execution mode of the platform."
        },
        {
            "setting_key": "active_source",
            "setting_value": "Stack Overflow",
            "setting_type": "string",
            "description": "Main active data source for the current platform version."
        }
    ]

    query = text("""
    INSERT INTO system_settings (
        setting_key,
        setting_value,
        setting_type,
        description,
        updated_at
    )
    VALUES (
        :setting_key,
        :setting_value,
        :setting_type,
        :description,
        :updated_at
    )
    ON CONFLICT (setting_key)
    DO NOTHING;
    """)

    with engine.begin() as connection:
        for setting in settings:
            setting["updated_at"] = datetime.now()
            connection.execute(query, setting)


def get_system_settings() -> pd.DataFrame:
    seed_default_settings()

    query = """
    SELECT
        setting_key,
        setting_value,
        setting_type,
        description,
        updated_at
    FROM system_settings
    ORDER BY setting_key;
    """

    return pd.read_sql(query, engine)


def get_setting(setting_key: str, default_value: str = "") -> str:
    seed_default_settings()

    query = text("""
    SELECT setting_value
    FROM system_settings
    WHERE setting_key = :setting_key
    LIMIT 1;
    """)

    with engine.begin() as connection:
        result = connection.execute(query, {"setting_key": setting_key}).fetchone()

    if result is None:
        return default_value

    return str(result[0])


def update_setting(setting_key: str, setting_value: str) -> None:
    seed_default_settings()

    query = text("""
    UPDATE system_settings
    SET
        setting_value = :setting_value,
        updated_at = :updated_at
    WHERE setting_key = :setting_key;
    """)

    with engine.begin() as connection:
        connection.execute(
            query,
            {
                "setting_key": setting_key,
                "setting_value": str(setting_value),
                "updated_at": datetime.now()
            }
        )

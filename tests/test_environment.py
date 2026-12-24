from pathlib import Path

from dotenv import dotenv_values


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_project_folders():
    required_folders = [
        "airflow/dags",
        "ingestion",
        "data_generator",
        "data_quality",
        "snowflake",
        "dbt",
        "terraform",
        "tests",
        "docs"
    ]

    for folder in required_folders:
        folder_path = PROJECT_ROOT / folder

        assert folder_path.is_dir(), (
            f"Missing project folder: {folder}"
        )


def test_environment_template():
    env_file = PROJECT_ROOT / ".env.example"

    assert env_file.is_file()

    config = dotenv_values(env_file)

    assert config.get("PROJECT_NAME") == "RetailFlow"


def test_required_configuration_keys():
    config = dotenv_values(
        PROJECT_ROOT / ".env.example"
    )

    required_keys = [
        "POSTGRES_HOST",
        "POSTGRES_PORT",
        "AWS_REGION",
        "S3_BUCKET_NAME",
        "SNOWFLAKE_ACCOUNT"
    ]

    for key in required_keys:
        assert key in config, (
            f"Missing configuration key: {key}"
        )
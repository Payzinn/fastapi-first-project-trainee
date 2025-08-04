from pydantic_settings import BaseSettings
# from pydantic import model_validator

class Settings(BaseSettings):
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str
    DB_HOST: str
    # DATABASE_URL: str = None

    # @model_validator(mode="before")
    # def get_database_url(cls, values):
    #     if isinstance(values, dict):
    #         db_user = values.get("DB_USER")
    #         db_pass = values.get("DB_PASS")
    #         db_host = values.get("DB_HOST")
    #         db_port = values.get("DB_PORT")
    #         db_name = values.get("DB_NAME")

    #         database_url = (
    #             f"postgresql+asyncpg://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}"
    #         )
    #         values["DATABASE_URL"] = database_url
    #     return values

    class Config:
        env_file = ".env"

settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class MyConfig(BaseSettings):
    GEMINI_API_KEY: str

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


config = MyConfig()  # type: ignore


if __name__ == "__main__":
    print(config.GEMINI_API_KEY)

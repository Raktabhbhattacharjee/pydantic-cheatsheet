from pydantic_settings import BaseSettings, SettingsConfigDict


class Setting(BaseSettings):
    """
    Settings Model
    --------------

    This model is used to manage application configuration.

    Instead of hardcoding values in the code,
    we load them from environment variables or a .env file.

    This is useful for things like:

        - database credentials
        - secret keys
        - API tokens
        - configuration values

    Pydantic automatically reads these values and
    converts them into a validated Python object.
    """

    model_config = SettingsConfigDict(env_file=".env")
    """
    SettingsConfigDict
    ------------------

    Used to configure how the settings model behaves.

    env_file=".env"

    Means Pydantic will read environment variables
    from a file named ".env".

    Example .env file:

        DATABASE_URL=postgresql://user:pass@localhost/db
        SECRET_KEY=mysecret123
    """

    DATABASE_URL: str
    """
    DATABASE_URL
    ------------

    Expected to be provided in the environment.

    Pydantic will read it automatically from:

        environment variables
        OR
        .env file
    """

    SECRET_KEY: str
    """
    SECRET_KEY
    ----------

    Secret value used for security purposes.

    Example uses:
        JWT signing
        session encryption
        API authentication
    """
    
    
settings = Setting()

print(settings.DATABASE_URL)
print(settings.SECRET_KEY)

'''BaseSettings
------------

Special Pydantic model used for application configuration.

Automatically reads values from:

- environment variables
- .env files


SettingsConfigDict
------------------

Used to configure settings behaviour.

Example:
env_file=".env"

Loads variables from a .env file.


Example Usage
-------------

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    DATABASE_URL: str
    SECRET_KEY: str


settings = Settings()'''
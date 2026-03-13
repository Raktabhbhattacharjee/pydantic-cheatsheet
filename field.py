from pydantic import BaseModel, Field


class Employee(BaseModel):
    """
    Employee model

    BaseModel:
    ----------
    This is the core Pydantic class. Any class that inherits from BaseModel
    becomes a data model with automatic validation, parsing, and type checking.

    When an object of this class is created, Pydantic will:
    1. Validate all fields
    2. Convert types if possible
    3. Raise a ValidationError if something is invalid
    """

    name: str = Field(
        ...,
        min_length=6,
        max_length=20,
        description="employee name"
    )
    """
    name field

    str
    ---
    Python type hint. Pydantic uses this as the expected type.

    Field(...)
    ---------
    Field is used to add validation rules and metadata to a field.

    ...
    ---
    Means the field is REQUIRED.
    If the user does not provide this value, validation will fail.

    min_length=6
    ------------
    Minimum allowed length for the string.

    max_length=20
    -------------
    Maximum allowed length for the string.

    description
    -----------
    Metadata used mainly in documentation systems like FastAPI OpenAPI docs.
    """

    salary: int = Field(
        ge=21,
        le=15
    )
    """
    salary field

    int
    ---
    Expected type is integer.

    ge=21
    -----
    Greater than or equal to 21.

    le=15
    -----
    Less than or equal to 15.

    NOTE:
    This constraint is logically impossible because:
    salary >= 21 AND salary <= 15 cannot both be true.

    Pydantic will always raise a ValidationError for any value.
    """


e = Employee(name="raktabh", salary=12)

print(e)
from pydantic import BaseModel, Field, field_validator, model_validator


class Register(BaseModel):
    """
    Register Model
    --------------

    This Pydantic model represents a user registration schema.

    When an object of this class is created, Pydantic will:

        1. Validate data types
        2. Apply Field constraints
        3. Run field validators
        4. Run model validators
        5. Create the final validated object

    If any rule fails, Pydantic raises a ValidationError.
    """

    username: str = Field(..., min_length=8)

    password: str

    re_password: str

    mobile: int

    @field_validator("mobile")
    @classmethod
    def validate_mobile(cls, value):
        """
        Field Validator
        ---------------

        field_validator("mobile")
        -------------------------
        This decorator registers a validation function
        for a specific field.

        When it runs:
            After Pydantic reads the 'mobile' field,
            it passes the value to this function.

        Purpose:
            Ensure the mobile number has exactly 10 digits.

        If validation fails:
            Raise ValueError → Pydantic converts it into ValidationError.
        """

        if len(str(value)) != 10:
            raise ValueError("mobile number should contain exactly 10 digits")

        return value


    @model_validator(mode="after")
    def pass_validation(self):
        """
        Model Validator
        ---------------

        model_validator(mode="after")
        -----------------------------

        Unlike field_validator, this validator runs on
        the entire model instead of a single field.

        It is useful when validation depends on multiple fields.

        Example use cases:

            - password confirmation
            - date range checks
            - start_date < end_date
            - price <= discount_price
            - cross-field business rules

        mode="after"
        ------------

        Means this validator runs AFTER all individual fields
        have already been validated.

        At this stage:
            - All fields exist
            - Types are correct
            - Field validators have run

        Therefore we can safely compare fields.

        In this example:
            password must match re_password.
        """

        if self.password != self.re_password:
            raise ValueError("passwords don't match")

        if len(self.password) < 6:
            raise ValueError("password must be at least 6 characters")

        return self


user = Register(
    username="raktabh123",
    password="abc123",
    re_password="abc123",
    mobile=1234567890
)

print(user)



"""
field_validator
---------------

Used to validate a specific field.

Runs after Pydantic reads that field's value.

Example:
    @field_validator("mobile")

Use cases:
    mobile length
    email format
    username rules


model_validator
---------------

Used to validate the entire model.

Runs when validation depends on multiple fields.

Example:
    password == re_password

mode="after"

Runs after:
    - type validation
    - field constraints
    - field validators

At this stage all fields are available."""
bad_user = Register(
    username="raktabh123",
    password="abc123",
    re_password="abc456",
    mobile=1234567890
)

print(bad_user)
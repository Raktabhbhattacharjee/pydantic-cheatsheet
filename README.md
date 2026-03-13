# Pydantic Fundamentals

A small repository dedicated to learning **Pydantic concepts and core fundamentals**.

The goal of this repo is **not to build a full application**, but to deeply understand how Pydantic works internally for:

* data validation
* schema definition
* serialization / deserialization
* environment configuration
* computed fields and validators

These concepts are heavily used in **FastAPI and modern Python backend systems**.

---

# Why This Repository Exists

Before building larger backend systems, I wanted to clearly understand:

* how data validation works
* how structured data models are defined
* how APIs safely accept external data
* how Python objects are converted to/from JSON

Pydantic provides a clean way to solve these problems.

This repository documents the **core building blocks of Pydantic** through small examples and experiments.

---

# Concepts Covered

## 1. BaseModel

The foundation of Pydantic.

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
```

`BaseModel` turns a normal Python class into a **validated data structure**.

When an object is created:

* input is parsed
* types are validated
* errors are raised if validation fails

---

## 2. Field Validation

Additional constraints can be applied using `Field`.

```python
from pydantic import Field

class User(BaseModel):
    username: str = Field(..., min_length=8)
    age: int = Field(..., ge=18)
```

Example rules:

* minimum length
* numeric ranges
* default values
* metadata for documentation

---

## 3. Custom Field Validators

Used to enforce custom validation rules.

```python
from pydantic import field_validator

class Register(BaseModel):
    mobile: int

    @field_validator("mobile")
    def validate_mobile(cls, value):
        if len(str(value)) != 10:
            raise ValueError("mobile must contain 10 digits")
        return value
```

This validator runs automatically when the model is created.

---

## 4. Model Validators

Used when validation depends on **multiple fields**.

Example: password confirmation.

```python
from pydantic import model_validator

class Register(BaseModel):
    password: str
    re_password: str

    @model_validator(mode="after")
    def validate_passwords(self):
        if self.password != self.re_password:
            raise ValueError("passwords do not match")
        return self
```

`model_validator` allows writing **cross-field validation logic**.

---

## 5. Computed Fields

Used to create dynamic values derived from other fields.

```python
from pydantic import computed_field

class CartItem(BaseModel):
    price: int
    quantity: int

    @computed_field
    @property
    def total_amount(self) -> int:
        return self.price * self.quantity
```

The user does not provide this value.
It is calculated automatically by the model.

---

## 6. Serialization

Convert a Pydantic model into a dictionary.

```python
student.model_dump()
```

Example output:

```python
{
    "name": "Alice",
    "age": 21
}
```

---

## 7. JSON Serialization

Convert the model to JSON.

```python
student.model_dump_json()
```

This is useful when returning responses in APIs.

---

## 8. Deserialization

Convert raw data (usually JSON or dict) into a Pydantic object.

```python
data = {
    "name": "Alice",
    "age": 21
}

student = Student(**data)
```

This process validates and parses the input.

---

## 9. Environment Settings

Pydantic can also manage application configuration.

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
```

Values are loaded from environment variables or `.env` files.

Example `.env`:

```
DATABASE_URL=postgresql://localhost/app
SECRET_KEY=my_secret
```

---

# Key Takeaways

Pydantic models act as:

```
Validated Data Structures
+
Parsing Layer
+
Serialization Layer
```

They are commonly used in backend systems to ensure:

* safe API input
* consistent data structures
* automatic JSON conversion
* configuration management

---

# Why This Matters for FastAPI

FastAPI uses Pydantic internally for:

* request validation
* response serialization
* query parameter parsing
* environment configuration

Understanding Pydantic makes FastAPI much easier to reason about.

---

# Repository Purpose

This repository is purely for **learning and experimentation**.

Instead of building a large project immediately, the focus here is to:

* understand concepts
* test validation behaviour
* explore how Pydantic models behave
* build a strong foundation for backend development

---

# Next Steps

After understanding the fundamentals, these concepts will be applied in larger projects using:

* FastAPI
* SQLAlchemy
* PostgreSQL
* Docker
* API system design

---

# Author

Raktabh Bhattacharjee
Backend engineering learner focusing on:

* Python backend systems
* distributed systems
* database design
* API architecture

---

# License

MIT

from pydantic import BaseModel


class Students(BaseModel):
    """
    Students Model
    --------------

    This Pydantic model represents a student entity.

    Fields:
        name  -> student's name
        email -> student's email
        age   -> student's age

    Pydantic models support two important operations:

    1️⃣ Deserialization
       Converting raw data (dict / JSON / external input)
       into a Python object.

    2️⃣ Serialization
       Converting a Python object into a dictionary or JSON
       so it can be sent over APIs or stored.
    """

    name: str
    email: str
    age: int


"""
-------------------------
DESERIALIZATION EXAMPLE
-------------------------

Deserialization means converting raw data into
a Python object.

Example input (usually from API request or JSON):
"""

data = {
    "name": "Raktabh",
    "email": "raktabh@test.com",
    "age": 21
}

"""
Pydantic will parse and validate this data
and create a Students object.
"""

student = Students(**data)

print(student)


"""
Output:

Students(name='Raktabh', email='raktabh@test.com', age=21)
"""


"""
-------------------------
SERIALIZATION EXAMPLE
-------------------------

Serialization means converting the Python object
back into a dictionary or JSON format.
"""

print(student.model_dump())

"""
Output:

{
    'name': 'Raktabh',
    'email': 'raktabh@test.com',
    'age': 21
}
"""


"""
JSON SERIALIZATION
------------------

Convert the model into JSON format.
"""

print(student.model_dump_json())

"""
Output:

{"name":"Raktabh","email":"raktabh@test.com","age":21}
"""


'''
Deserialization
---------------

Converting raw input data (dict / JSON)
into a Python object.

Example:
data -> Students(**data)


Serialization
-------------

Converting a Python object into a dict
or JSON format.

Example:
student.model_dump()
student.model_dump_json()'''

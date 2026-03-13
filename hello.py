# Importing required tools from Pydantic and typing

from pydantic import BaseModel, PositiveInt
from typing import List, Literal, Optional


class Orders(BaseModel):
    """
    Orders Model
    ------------

    BaseModel:
    ----------
    Core Pydantic class. Any class inheriting from BaseModel becomes
    a validated data model.

    When an instance is created:
        1. Input data is validated
        2. Types are enforced or converted
        3. If validation fails → ValidationError is raised
    """

    user_id: PositiveInt
    """
    PositiveInt
    -----------
    Special Pydantic type.

    Ensures the integer is strictly positive (> 0).

    Example:
        valid  -> 1, 5, 100
        invalid -> 0, -1, -10

    Why useful:
        Common for database IDs where negative values make no sense.
    """

    product_id: List[int]
    """
    List[int]
    ---------
    Comes from Python's typing module.

    Means:
        A list containing integers only.

    Example valid:
        [1, 2, 3]

    Example invalid:
        [1, "2", "apple"]

    Pydantic will validate every element in the list.
    """

    payment: Literal['online', 'cash']
    """
    Literal
    -------
    Restricts the field to specific allowed values.

    In this case:
        payment must be either 'online' or 'cash'

    Example valid:
        'online'
        'cash'

    Example invalid:
        'card'
        'paypal'

    Useful when the allowed values are fixed.
    """

    delivery_note: Optional[str] = None
    """
    Optional[str]
    -------------
    Means the field can be:
        - a string
        - None

    = None
    ------
    Default value.

    If the user does not provide delivery_note,
    it will automatically be set to None.

    Example:
        delivery_note = "Leave at the door"
        delivery_note = None
    """


# Creating an order object

order = Orders(
    user_id=10,
    product_id=[1, 2, 3],
    payment='cash'
)

print(order)

from pydantic import BaseModel, computed_field


class Cartitems(BaseModel):
    """
    Cartitems Model
    ---------------

    Represents a cart item in a shopping system.

    Fields:
        user_id     -> user who owns the cart
        product_id  -> product in the cart
        price       -> price per item
        quantity    -> number of items

    This model also defines a computed field `total_amount`.
    """

    user_id: int
    product_id: int
    price: int
    quantity: int

    @computed_field
    @property
    def total_amount(self) -> int:
        """
        computed_field
        --------------

        A computed field is a dynamic value derived
        from other fields in the model.

        The user does NOT provide this value.

        Instead the model calculates it automatically.

        In this example:

            total_amount = price * quantity

        Important rules:

        • Must return a value
        • Usually has a return type annotation
        • Uses @property so it behaves like a field
        """

        return self.price * self.quantity


cart = Cartitems(user_id=1, product_id=1, price=10, quantity=4)

print(cart)
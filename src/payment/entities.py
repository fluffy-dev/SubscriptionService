from dataclasses import dataclass


@dataclass
class PaymentEntity:
    """Domain entity representing a Payment.

    Used for data transfer between Service and Repository layers to decouple
    business logic from specific database implementations or API schemas.

    Attributes:
        user_id: ID of the user creating the payment.
        tariff_slug: Identifier of the selected tariff.
        amount: Payment amount in rubles.
        description: Human-readable payment description.
        method: Payment method used.
        provider: Payment provider used.
        status: Current payment status.
        payment_link: Generated payment URL.
    """

    user_id: int
    tariff_slug: str
    amount: int
    description: str
    method: str
    provider: str
    status: str
    payment_link: str

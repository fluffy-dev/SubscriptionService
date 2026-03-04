from typing import Optional
from pydantic import BaseModel


class TariffDTO(BaseModel):
    """Public-facing DTO representing a subscription tariff.

    Attributes:
        slug: Unique identifier for the tariff (e.g. '1_month').
        name: Human-readable name of the tariff.
        duration_days: Subscription duration in days.
        price: Price in rubles.
    """

    slug: str
    name: str
    duration_days: int
    price: int


class CreatePaymentDTO(BaseModel):
    """DTO for incoming payment creation requests.

    Attributes:
        tariff_slug: Identifier of the selected tariff.
        method: Payment method (e.g. 'sbp', 'card').
        provider: Payment provider name (e.g. 'provider1').
    """

    tariff_slug: str
    method: str
    provider: str


class PaymentDTO(BaseModel):
    """DTO representing a persisted payment record.

    Attributes:
        id: Primary key of the payment.
        user_id: ID of the user who created the payment.
        tariff_slug: Identifier of the tariff used.
        amount: Payment amount in rubles.
        description: Human-readable payment description.
        method: Payment method used.
        provider: Payment provider used.
        status: Current payment status.
        payment_link: Generated payment URL.
    """

    id: int
    user_id: int
    tariff_slug: str
    amount: int
    description: str
    method: str
    provider: str
    status: str
    payment_link: str


class PaymentResponseDTO(BaseModel):
    """DTO for the payment creation API response.

    Attributes:
        payment_id: ID of the created payment record.
        payment_link: URL where user completes the payment.
        amount: Payment amount in rubles.
        status: Initial payment status.
    """

    payment_id: int
    payment_link: str
    amount: int
    status: str

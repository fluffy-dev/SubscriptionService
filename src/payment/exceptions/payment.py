from src.libs.exceptions import NotFound


class TariffNotFound(NotFound):
    """Raised when the requested tariff slug does not match any configured tariff."""


class PaymentNotFound(NotFound):
    """Raised when the requested payment record cannot be found in the database."""


class InvalidPaymentMethod(Exception):
    """Raised when the specified payment method is not in the list of supported methods."""


class InvalidPaymentProvider(Exception):
    """Raised when the specified payment provider is not in the list of supported providers."""

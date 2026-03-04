from urllib.parse import urlencode

from src.config.payment import settings as payment_settings


class PaymentGateway:
    """Gateway for interacting with external payment providers.

    This class isolates the external payment provider interaction.
    To add a new payment provider, extend the logic in the
    make_new_payment method or implement provider-specific subclasses.
    """

    @classmethod
    def make_new_payment(
        cls,
        amount: int,
        description: str,
        user_id: int,
        method: str,
        provider: str,
    ) -> str:
        """Creates a new payment and returns a payment link.

        This method constructs a payment URL by encoding the payment parameters
        as query string parameters. In a production environment, this would
        integrate with real payment provider APIs.

        Args:
            amount: Payment amount in rubles.
            description: Human-readable payment description.
            user_id: ID of the user initiating the payment.
            method: Payment method (e.g. 'sbp', 'card').
            provider: Payment provider name (e.g. 'provider1').

        Returns:
            A payment URL string that the user can use to complete the payment.
        """
        base_url = payment_settings.payment_base_url

        query_params = {
            "amount": amount,
            "desc": description,
            "user_id": user_id,
            "method": method,
            "provider": provider,
        }

        return f"{base_url}?{urlencode(query_params)}"

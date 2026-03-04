from src.payment.dto import TariffDTO
from src.payment.exceptions.payment import TariffNotFound
from src.config.payment import settings as payment_settings


class TariffService:
    """Service responsible for tariff data retrieval.

    Reads tariff configuration from application settings and provides
    lookup methods for tariff information.
    """

    TARIFFS = [
        TariffDTO(
            slug="1_month",
            name="1 месяц",
            duration_days=payment_settings.tariff_1_month_days,
            price=payment_settings.tariff_1_month_price,
        ),
        TariffDTO(
            slug="6_months",
            name="6 месяцев",
            duration_days=payment_settings.tariff_6_month_days,
            price=payment_settings.tariff_6_month_price,
        ),
        TariffDTO(
            slug="12_months",
            name="1 год",
            duration_days=payment_settings.tariff_12_month_days,
            price=payment_settings.tariff_12_month_price,
        ),
    ]

    def get_all(self) -> list[TariffDTO]:
        """Returns all available subscription tariffs.

        Returns:
            A list of TariffDTO objects representing all configured tariffs.
        """
        return self.TARIFFS

    def get_by_slug(self, slug: str) -> TariffDTO:
        """Retrieves a specific tariff by its unique slug identifier.

        Args:
            slug: The unique identifier of the tariff (e.g. '1_month').

        Returns:
            The matching TariffDTO.

        Raises:
            TariffNotFound: If no tariff matches the provided slug.
        """
        for tariff in self.TARIFFS:
            if tariff.slug == slug:
                return tariff
        raise TariffNotFound(f"Tariff '{slug}' not found")

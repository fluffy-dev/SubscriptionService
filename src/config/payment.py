from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuration for payment tariffs, methods, and providers.

    All values are loaded from environment variables and can be overridden
    via the .env file without modifying the source code.

    Attributes:
        payment_base_url: Base URL used for constructing payment links.
        tariff_1_month_price: Price in rubles for the 1-month subscription.
        tariff_6_month_price: Price in rubles for the 6-month subscription.
        tariff_12_month_price: Price in rubles for the 12-month subscription.
        tariff_1_month_days: Duration in days for the 1-month subscription.
        tariff_6_month_days: Duration in days for the 6-month subscription.
        tariff_12_month_days: Duration in days for the 12-month subscription.
        available_payment_methods: Comma-separated list of supported payment methods.
        available_payment_providers: Comma-separated list of supported payment providers.
    """

    payment_base_url: str = Field(
        "https://payment_link.com", alias="PAYMENT_BASE_URL"
    )

    tariff_1_month_price: int = Field(199, alias="TARIFF_1_MONTH_PRICE")
    tariff_6_month_price: int = Field(849, alias="TARIFF_6_MONTH_PRICE")
    tariff_12_month_price: int = Field(1699, alias="TARIFF_12_MONTH_PRICE")

    tariff_1_month_days: int = Field(30, alias="TARIFF_1_MONTH_DAYS")
    tariff_6_month_days: int = Field(180, alias="TARIFF_6_MONTH_DAYS")
    tariff_12_month_days: int = Field(365, alias="TARIFF_12_MONTH_DAYS")

    available_payment_methods: str = Field(
        "sbp,card", alias="AVAILABLE_PAYMENT_METHODS"
    )
    available_payment_providers: str = Field(
        "provider1,provider2", alias="AVAILABLE_PAYMENT_PROVIDERS"
    )

    @property
    def methods_list(self) -> list[str]:
        """Returns the available payment methods as a list."""
        return [m.strip() for m in self.available_payment_methods.split(",") if m.strip()]

    @property
    def providers_list(self) -> list[str]:
        """Returns the available payment providers as a list."""
        return [p.strip() for p in self.available_payment_providers.split(",") if p.strip()]


settings = Settings()

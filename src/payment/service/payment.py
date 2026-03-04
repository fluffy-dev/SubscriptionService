from src.payment.dto import CreatePaymentDTO, PaymentResponseDTO, TariffDTO
from src.payment.entities import PaymentEntity
from src.payment.exceptions.payment import InvalidPaymentMethod, InvalidPaymentProvider
from src.payment.service.gateway import PaymentGateway
from src.payment.dependencies.tariff.service import ITariffService
from src.payment.dependencies.payment.repository import IPaymentRepository
from src.config.payment import settings as payment_settings


class PaymentService:
    """Service layer responsible for orchestrating payment creation.

    This service validates payment parameters, retrieves tariff information,
    generates a payment link via the PaymentGateway, and persists the
    payment record through the repository.
    """

    def __init__(
        self,
        repository: IPaymentRepository,
        tariff_service: ITariffService,
    ):
        self.repository = repository
        self.tariff_service = tariff_service

    async def create_payment(
        self, user_id: int, dto: CreatePaymentDTO
    ) -> PaymentResponseDTO:
        """Creates a new payment for a given user and tariff.

        Validates the payment method and provider against the configured
        allowed values, retrieves the tariff details, generates a payment
        link through the gateway, and persists the payment record.

        Args:
            user_id: The ID of the authenticated user creating the payment.
            dto: The payment creation parameters including tariff, method,
                 and provider.

        Returns:
            A PaymentResponseDTO containing the payment ID, link, amount,
            and initial status.

        Raises:
            InvalidPaymentMethod: If the specified method is not supported.
            InvalidPaymentProvider: If the specified provider is not supported.
            TariffNotFound: If the specified tariff slug does not exist.
        """
        self._validate_method(dto.method)
        self._validate_provider(dto.provider)

        tariff: TariffDTO = self.tariff_service.get_by_slug(dto.tariff_slug)

        description = f"Оплата подписки «{tariff.name}» на {tariff.duration_days} дней"

        payment_link = PaymentGateway.make_new_payment(
            amount=tariff.price,
            description=description,
            user_id=user_id,
            method=dto.method,
            provider=dto.provider,
        )

        entity = PaymentEntity(
            user_id=user_id,
            tariff_slug=dto.tariff_slug,
            amount=tariff.price,
            description=description,
            method=dto.method,
            provider=dto.provider,
            status="pending",
            payment_link=payment_link,
        )

        payment = await self.repository.create(entity)

        return PaymentResponseDTO(
            payment_id=payment.id,
            payment_link=payment.payment_link,
            amount=payment.amount,
            status=payment.status,
        )

    @staticmethod
    def _validate_method(method: str) -> None:
        """Validates that the payment method is in the allowed list.

        Args:
            method: The payment method to validate.

        Raises:
            InvalidPaymentMethod: If the method is not supported.
        """
        if method not in payment_settings.methods_list:
            raise InvalidPaymentMethod(
                f"Method '{method}' is not supported. "
                f"Available methods: {', '.join(payment_settings.methods_list)}"
            )

    @staticmethod
    def _validate_provider(provider: str) -> None:
        """Validates that the payment provider is in the allowed list.

        Args:
            provider: The payment provider to validate.

        Raises:
            InvalidPaymentProvider: If the provider is not supported.
        """
        if provider not in payment_settings.providers_list:
            raise InvalidPaymentProvider(
                f"Provider '{provider}' is not supported. "
                f"Available providers: {', '.join(payment_settings.providers_list)}"
            )

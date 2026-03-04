from typing import List

from fastapi import APIRouter

from src.payment.dto import TariffDTO, CreatePaymentDTO, PaymentResponseDTO
from src.payment.dependencies.payment.service import IPaymentService
from src.payment.dependencies.tariff.service import ITariffService
from src.auth.dependencies.current_user import ICurrentUser
from src.config.payment import settings as payment_settings

router = APIRouter(prefix="/payment", tags=["Payment"])


@router.get("/tariffs", response_model=List[TariffDTO])
async def get_tariffs(tariff_service: ITariffService):
    """Returns all available subscription tariffs.

    Args:
        tariff_service: The tariff service dependency.

    Returns:
        A list of available subscription tariffs with prices and durations.
    """
    return tariff_service.get_all()


@router.get("/methods", response_model=List[str])
async def get_methods():
    """Returns all available payment methods.

    Returns:
        A list of supported payment method identifiers (e.g. 'sbp', 'card').
    """
    return payment_settings.methods_list


@router.get("/providers", response_model=List[str])
async def get_providers():
    """Returns all available payment providers.

    Returns:
        A list of supported payment provider names (e.g. 'provider1', 'provider2').
    """
    return payment_settings.providers_list


@router.post("/create", response_model=PaymentResponseDTO)
async def create_payment(
    dto: CreatePaymentDTO,
    current_user: ICurrentUser,
    service: IPaymentService,
):
    """Creates a new payment for the authenticated user.

    Validates the payment parameters, retrieves tariff data, generates
    a payment link, and persists the payment record.

    Args:
        dto: The payment creation parameters (tariff, method, provider).
        current_user: The authenticated user (injected by dependency).
        service: The payment service dependency.

    Returns:
        A PaymentResponseDTO containing the payment ID, link, amount, and status.
    """
    return await service.create_payment(
        user_id=current_user.id,
        dto=dto,
    )

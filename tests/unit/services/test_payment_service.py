import pytest
from unittest.mock import AsyncMock, patch, MagicMock

from src.payment.dto import CreatePaymentDTO, TariffDTO
from src.payment.entities import PaymentEntity
from src.payment.service.payment import PaymentService
from src.payment.exceptions.payment import InvalidPaymentMethod, InvalidPaymentProvider, TariffNotFound


@pytest.fixture
def mock_repo():
    return AsyncMock()


@pytest.fixture
def mock_tariff_service():
    service = MagicMock()
    service.get_by_slug.return_value = TariffDTO(
        slug="1_month",
        name="1 месяц",
        duration_days=30,
        price=199
    )
    return service


@pytest.fixture
def payment_service(mock_repo, mock_tariff_service):
    return PaymentService(repository=mock_repo, tariff_service=mock_tariff_service)


@pytest.mark.asyncio
async def test_create_payment_success(payment_service, mock_repo, mock_tariff_service):
    user_id = 1
    dto = CreatePaymentDTO(tariff_slug="1_month", method="card", provider="provider1")
    
    mock_created_payment = MagicMock()
    mock_created_payment.id = 100
    mock_created_payment.amount = 199
    mock_created_payment.status = "pending"
    mock_created_payment.payment_link = "https://payment_link.com?amount=199&desc=..."
    mock_repo.create.return_value = mock_created_payment

    response = await payment_service.create_payment(user_id, dto)

    assert response.payment_id == 100
    assert response.amount == 199
    assert response.status == "pending"
    assert response.payment_link == mock_created_payment.payment_link

    # Verify repository was called with correct Entity
    mock_repo.create.assert_called_once()
    called_entity = mock_repo.create.call_args[0][0]
    assert isinstance(called_entity, PaymentEntity)
    assert called_entity.user_id == user_id
    assert called_entity.tariff_slug == dto.tariff_slug
    assert called_entity.method == dto.method
    assert called_entity.provider == dto.provider
    assert "https://payment_link.com" in called_entity.payment_link


@pytest.mark.asyncio
async def test_create_payment_invalid_method(payment_service):
    user_id = 1
    dto = CreatePaymentDTO(tariff_slug="1_month", method="invalid_method", provider="provider1")
    
    with pytest.raises(InvalidPaymentMethod):
        await payment_service.create_payment(user_id, dto)


@pytest.mark.asyncio
async def test_create_payment_invalid_provider(payment_service):
    user_id = 1
    dto = CreatePaymentDTO(tariff_slug="1_month", method="card", provider="invalid_provider")
    
    with pytest.raises(InvalidPaymentProvider):
        await payment_service.create_payment(user_id, dto)


@pytest.mark.asyncio
async def test_create_payment_tariff_not_found(payment_service, mock_tariff_service):
    mock_tariff_service.get_by_slug.side_effect = TariffNotFound("Not found")
    user_id = 1
    dto = CreatePaymentDTO(tariff_slug="invalid", method="card", provider="provider1")
    
    with pytest.raises(TariffNotFound):
        await payment_service.create_payment(user_id, dto)

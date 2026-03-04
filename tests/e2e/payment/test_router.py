import pytest
from httpx import AsyncClient
from sqlalchemy import select

from src.auth.models.user import UserModel
from src.auth.service.password import PasswordService
from src.payment.models.payment import PaymentModel

pytestmark = pytest.mark.asyncio


@pytest.fixture
async def authenticated_client(client: AsyncClient, db_session) -> AsyncClient:
    """Fixture that generates an authenticated client."""
    password = "securePassword123"
    hashed = PasswordService.get_password_hash(password)
    user = UserModel(
        name="Test User",
        login="test_user",
        email="test_user@test.com",
        password=hashed,
    )
    db_session.add(user)
    await db_session.commit()

    # Login to set cookies on the client
    response = await client.post(
        "/v1/auth/login", json={"login": "test_user", "password": password}
    )
    assert response.status_code == 200
    return client


async def test_get_tariffs(client: AsyncClient):
    """Test getting all available subscription tariffs."""
    response = await client.get("/v1/payment/tariffs")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 3
    slugs = [tariff["slug"] for tariff in data]
    assert "1_month" in slugs
    assert "6_months" in slugs
    assert "12_months" in slugs


async def test_get_methods(client: AsyncClient):
    """Test getting available payment methods."""
    response = await client.get("/v1/payment/methods")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert "sbp" in data


async def test_get_providers(client: AsyncClient):
    """Test getting available payment providers."""
    response = await client.get("/v1/payment/providers")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert "provider1" in data


async def test_create_payment_success(authenticated_client: AsyncClient, db_session):
    """Test creating a payment with valid payload."""
    payload = {
        "tariff_slug": "1_month",
        "method": "card",
        "provider": "provider1"
    }

    response = await authenticated_client.post("/v1/payment/create", json=payload)
    
    # Assert successful creation
    assert response.status_code == 200
    data = response.json()
    assert "payment_id" in data
    assert "payment_link" in data
    assert data["amount"] == 199
    assert data["status"] == "pending"
    assert "https://payment_link.com?" in data["payment_link"]
    
    # Verify in DB
    stmt = select(PaymentModel).where(PaymentModel.id == data["payment_id"])
    result = await db_session.execute(stmt)
    payment = result.scalar_one_or_none()
    
    assert payment is not None
    assert payment.tariff_slug == "1_month"
    assert payment.method == "card"
    assert payment.provider == "provider1"
    assert payment.amount == 199
    assert payment.status == "pending"
    assert payment.payment_link == data["payment_link"]


async def test_create_payment_unauthenticated(client: AsyncClient):
    """Test creating a payment without authentication fails."""
    payload = {
        "tariff_slug": "1_month",
        "method": "card",
        "provider": "provider1"
    }
    response = await client.post("/v1/payment/create", json=payload)
    assert response.status_code == 401


async def test_create_payment_invalid_tariff(authenticated_client: AsyncClient):
    """Test creating a payment with nonexistent tariff returns 404."""
    payload = {
        "tariff_slug": "invalid_slug",
        "method": "card",
        "provider": "provider1"
    }
    response = await authenticated_client.post("/v1/payment/create", json=payload)
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


async def test_create_payment_invalid_method(authenticated_client: AsyncClient):
    """Test creating a payment with invalid method returns 400."""
    payload = {
        "tariff_slug": "1_month",
        "method": "invalid_method",
        "provider": "provider1"
    }
    response = await authenticated_client.post("/v1/payment/create", json=payload)
    assert response.status_code == 400
    assert "not supported" in response.json()["detail"].lower()


async def test_create_payment_invalid_provider(authenticated_client: AsyncClient):
    """Test creating a payment with invalid provider returns 400."""
    payload = {
        "tariff_slug": "1_month",
        "method": "card",
        "provider": "invalid_provider"
    }
    response = await authenticated_client.post("/v1/payment/create", json=payload)
    assert response.status_code == 400
    assert "not supported" in response.json()["detail"].lower()

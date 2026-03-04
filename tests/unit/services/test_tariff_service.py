import pytest

from src.payment.service.tariff import TariffService
from src.payment.exceptions.payment import TariffNotFound


@pytest.fixture
def tariff_service():
    return TariffService()


def test_get_all_tariffs(tariff_service):
    tariffs = tariff_service.get_all()
    assert len(tariffs) == 3
    slugs = [t.slug for t in tariffs]
    assert "1_month" in slugs
    assert "6_months" in slugs
    assert "12_months" in slugs


def test_get_by_slug_success(tariff_service):
    tariff = tariff_service.get_by_slug("1_month")
    assert tariff.slug == "1_month"
    assert tariff.name == "1 месяц"
    assert tariff.price == 199
    assert tariff.duration_days == 30


def test_get_by_slug_not_found(tariff_service):
    with pytest.raises(TariffNotFound):
        tariff_service.get_by_slug("invalid_slug")

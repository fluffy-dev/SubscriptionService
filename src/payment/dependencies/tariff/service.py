from fastapi import Depends
from typing import Annotated

from src.payment.service.tariff import TariffService

ITariffService: type[TariffService] = Annotated[TariffService, Depends()]

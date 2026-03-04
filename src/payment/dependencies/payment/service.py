from fastapi import Depends
from typing import Annotated

from src.payment.service.payment import PaymentService

IPaymentService: type[PaymentService] = Annotated[PaymentService, Depends()]

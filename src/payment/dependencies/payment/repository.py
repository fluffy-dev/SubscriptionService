from fastapi import Depends
from typing import Annotated

from src.payment.repositories.payment import PaymentRepository

IPaymentRepository: type[PaymentRepository] = Annotated[PaymentRepository, Depends()]

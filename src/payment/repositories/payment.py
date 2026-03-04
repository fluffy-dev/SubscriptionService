from typing import Optional, List

from sqlalchemy import select

from src.payment.entities import PaymentEntity
from src.payment.dto import PaymentDTO
from src.payment.models.payment import PaymentModel
from src.config.database.session import ISession


class PaymentRepository:
    """Repository for handling Payment database operations using SQLAlchemy."""

    def __init__(self, session: ISession) -> None:
        self.session: ISession = session

    async def create(self, entity: PaymentEntity) -> PaymentDTO:
        """Persists a new payment record to the database.

        Args:
            entity: The domain entity containing payment data.

        Returns:
            The created payment as a PaymentDTO with the assigned database ID.
        """
        instance = PaymentModel(
            user_id=entity.user_id,
            tariff_slug=entity.tariff_slug,
            amount=entity.amount,
            description=entity.description,
            method=entity.method,
            provider=entity.provider,
            status=entity.status,
            payment_link=entity.payment_link,
        )
        self.session.add(instance)
        await self.session.commit()
        await self.session.refresh(instance)
        return self._get_dto(instance)

    async def get(self, pk: int) -> Optional[PaymentDTO]:
        """Retrieves a single payment by its primary key ID.

        Args:
            pk: The unique identifier of the payment.

        Returns:
            The payment DTO if found, otherwise None.
        """
        instance = await self.session.get(PaymentModel, pk)
        return self._get_dto(instance) if instance else None

    async def get_list_by_user(self, user_id: int) -> List[PaymentDTO]:
        """Retrieves all payments for a specific user.

        Args:
            user_id: The ID of the user whose payments to retrieve.

        Returns:
            A list of payment DTOs. Returns an empty list if no payments exist.
        """
        stmt = select(PaymentModel).where(PaymentModel.user_id == user_id)
        result = await self.session.execute(stmt)
        instances = result.scalars().all()
        return [self._get_dto(instance) for instance in instances]

    @staticmethod
    def _get_dto(instance: PaymentModel) -> PaymentDTO:
        """Converts a PaymentModel instance into a PaymentDTO."""
        return PaymentDTO(
            id=instance.id,
            user_id=instance.user_id,
            tariff_slug=instance.tariff_slug,
            amount=instance.amount,
            description=instance.description,
            method=instance.method,
            provider=instance.provider,
            status=instance.status,
            payment_link=instance.payment_link,
        )

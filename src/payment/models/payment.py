from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.libs.base_model import Base


class PaymentModel(Base):
    """SQLAlchemy ORM model representing the 'payments' table.

    This model maps the payment entity to the relational database structure.

    Attributes:
        __tablename__: The name of the table in the database ('payments').
        user_id: Foreign key referencing the user who initiated the payment.
        tariff_slug: Identifier of the subscription tariff used.
        amount: Payment amount in rubles.
        description: Human-readable description of the payment.
        method: Payment method (e.g. 'sbp', 'card').
        provider: Payment provider name (e.g. 'provider1').
        status: Current status of the payment (default 'pending').
        payment_link: URL for the payment page.
    """

    __tablename__ = "payments"

    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    tariff_slug: Mapped[str] = mapped_column(String(50))
    amount: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(String(255))
    method: Mapped[str] = mapped_column(String(50))
    provider: Mapped[str] = mapped_column(String(50))
    status: Mapped[str] = mapped_column(String(50), default="pending")
    payment_link: Mapped[str] = mapped_column(String(512))

    user = relationship("UserModel", backref="payments")

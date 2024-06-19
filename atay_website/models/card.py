from sqlalchemy import (
    Column,
    Boolean,
    Integer, Double,
    DateTime
)
from atay_website.database import Base
from datetime import datetime

class CardStatus(Base):
    __tablename__: str = 'cards'

    id: int = Column(Integer, primary_key=True, nullable=False)

    struct_id: int = Column(Integer, nullable=False)
    card_id: int = Column(Integer, nullable=False)

    x_coordinate: float = Column(Double, nullable=False)
    y_coordinate: float = Column(Double, nullable=False)
    z_coordinate: float = Column(Double, nullable=False)

    is_active: bool = Column(Boolean, default=False, nullable=False)
    expires_in: datetime = Column(DateTime, nullable=False)

    def __repr__(self) -> str:
        return f'<CardStatus: {self.card_id}@{self.struct_id}>'

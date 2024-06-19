from sqlalchemy import (
    Column,
    Boolean,
    Integer,
    REAL,
    Text,
    DateTime
)
from atay_website.database import Base

from datetime import datetime, UTC

class Structure(Base):
    __tablename__ = 'structures'

    struct_id: int = Column(Integer, primary_key=True, nullable=False)

    added_by: str = Column(Text, nullable=False)
    struct_address: str = Column(Text, nullable=False)
    is_collapsed: bool = Column(Boolean, default=False, nullable=False)

    risk: int = Column(Integer, default=1, nullable=False)
    when_risk_appeared: datetime = Column(DateTime, default=None)

    coordinates: str = Column(Text, nullable=False)
    x_length: float = Column(REAL, nullable=False)
    y_length: float = Column(REAL, nullable=False)
    z_length: float = Column(REAL, nullable=False)

    card_count: int = Column(Integer, default=4, nullable=False)
    created_at: datetime = Column(DateTime, default=datetime.now(UTC), nullable=False)

    def __repr__(self) -> str:
        return '<Structure: %d>' % self.struct_id

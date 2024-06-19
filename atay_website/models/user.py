from sqlalchemy import (
    Column,
    Integer,
    Text,
    VARCHAR,
    DateTime
)
from atay_website.database import Base

from datetime import UTC
import datetime

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(VARCHAR(255), unique=True, nullable=False)

    name = Column(Text, nullable=False)
    email = Column(VARCHAR(255), unique=True, nullable=False)
    password = Column(Text, nullable=False)

    created_at = Column(DateTime, default=datetime.datetime.now(UTC), nullable=False)
    updated_at = Column(DateTime, default=datetime.datetime.now(UTC), onupdate=datetime.datetime.now(UTC),
                        nullable=True)

    def __repr__(self) -> str:
        return '<User %s>' % self.user_id

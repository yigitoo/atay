from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text
)
from atay_website.database import Base
from datetime import datetime, UTC

from typing import Any, TypeVar

T = TypeVar('T', bound='Compliment')

class Compliment(Base):
    __tablename__: str = 'compliments'

    id: int = Column(Integer, primary_key=True, nullable=False)

    sender: str = Column(Text, nullable=False)

    category: str = Column(String(255), nullable=False)
    message: str = Column(Text, nullable=False)

    when_compliment_sended: datetime  = Column(DateTime, nullable=False)


    def __repr__(self) -> str:
        return f'<Complaint: {self.id}@{self.sender}>'

    @classmethod
    def from_dict(cls: T, dictionary: dict[str, Any], user_id: int) -> T:
        return cls(
            sender = user_id,
            category = dictionary.get('category'),
            message = dictionary.get('message'),
            when_compliment_sended = datetime.now(UTC)
        )



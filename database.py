from sqlalchemy import (
    Column,
    Integer,
    DateTime,
    String
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.dialects.mysql import (
    DATETIME,
    INTEGER,
    TEXT,
    VARCHAR
)

import datetime
from datetime import UTC

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = Column(INTEGER, primary_key = True, nullable=False)
    user_id = Column(VARCHAR(255), unique = True, nullable=False)
    name = Column(TEXT, nullable=False)
    email = Column(VARCHAR(255), unique = True, nullable=False)
    password = Column(TEXT, nullable=False)
    created_at = Column(DATETIME, default=datetime.datetime.now(UTC), nullable=False)
    updated_at = Column(DATETIME, onupdate=datetime.datetime.now(UTC), nullable=True)

    def __repr__(self):
        return '<User %r>' % self.public_id

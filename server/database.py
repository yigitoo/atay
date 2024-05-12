from sqlalchemy import (
    Column,
)
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.dialects.mysql import (
    DATETIME,
    INTEGER,
    TEXT,
    VARCHAR,
    REAL,
    DOUBLE,
    BOOLEAN,
)
from geoalchemy2 import Geometry

import datetime
from datetime import UTC

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'users'

    id = Column(INTEGER, primary_key=True, nullable=False)
    user_id = Column(VARCHAR(255), unique=True, nullable=False)

    name = Column(TEXT, nullable=False)
    email = Column(VARCHAR(255), unique=True, nullable=False)
    password = Column(TEXT, nullable=False)

    created_at = Column(DATETIME, default=datetime.datetime.now(UTC), nullable=False)
    updated_at = Column(DATETIME, default=datetime.datetime.now(UTC), onupdate=datetime.datetime.now(UTC),
                        nullable=True)

    def __repr__(self) -> str:
        return '<User %s>' % self.user_id


class Structure(db.Model):
    __tablename__ = 'structures'

    struct_id = Column(INTEGER, primary_key=True, nullable=False)

    added_by = Column(TEXT, nullable=False)
    struct_address = Column(TEXT, nullable=False)
    is_collapsed = Column(BOOLEAN, default=False, nullable=False)

    risk = Column(INTEGER, default=1, nullable=False)
    when_risk_appeared = Column(DATETIME, default=None)

    coordinates = Column(TEXT, nullable=False)
    x_length = Column(REAL, nullable=False)
    y_length = Column(REAL, nullable=False)
    z_length = Column(REAL, nullable=False)

    card_count = Column(INTEGER, default=4, nullable=False)
    created_at = Column(DATETIME, default=datetime.datetime.now(UTC), nullable=False)

    def __repr__(self) -> str:
        return '<Structure: %d>' % self.struct_id


class CardDataset(db.Model):
    __tablename__ = 'card_datasets'

    id = Column(INTEGER, primary_key=True, nullable=False)

    struct_id = Column(INTEGER, nullable=False)
    card_id = Column(INTEGER, nullable=False)

    accel_x = Column(DOUBLE, nullable=False)
    accel_y = Column(DOUBLE, nullable=False)
    accel_z = Column(DOUBLE, nullable=False)

    gyro_x = Column(DOUBLE, nullable=False)
    gyro_y = Column(DOUBLE, nullable=False)
    gyro_z = Column(DOUBLE, nullable=False)

    upload_time = Column(DATETIME, nullable=False)

    def __repr__(self) -> str:
        return '<CarDataset: %d>' % self.id


class Card(db.Model):
    __tablename__: str= 'cards'

    id = Column(INTEGER, primary_key=True, nullable=False)

    struct_id = Column(INTEGER, nullable=False)
    card_id = Column(INTEGER, nullable=False)

    x_coordinate = Column(DOUBLE, nullable=False)
    y_coordinate = Column(DOUBLE, nullable=False)
    z_coordinate = Column(DOUBLE, nullable=False)

    is_active = Column(BOOLEAN, default=False, nullable=False)
    expires_in = Column(DATETIME, nullable=False)

    def __repr__(self) -> str:
        return f'<Card: {self.card_id}@{self.struct_id}>'

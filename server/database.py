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
    id = Column(INTEGER, primary_key = True, nullable=False)
    user_id = Column(VARCHAR(255), unique = True, nullable=False)

    name = Column(TEXT, nullable=False)
    email = Column(VARCHAR(255), unique = True, nullable=False)
    password = Column(TEXT, nullable=False)

    created_at = Column(DATETIME, default=datetime.datetime.now(UTC), nullable=False)
    updated_at = Column(DATETIME, onupdate=datetime.datetime.now(UTC), nullable=True)

    def __repr__(self):
        return '<User %r>' % self.public_id

class Structure(db.Model):
    __tablename__ = 'structures'
    struct_id = Column(INTEGER, primary_key=True, nullable=False)

    added_by = Column(TEXT, nullable=False)
    struct_address = Column(TEXT, nullable=False)

    risk = Column(INTEGER, nullable=False)
    when_risk_appeared = Column(DATETIME, nullable=False)

    coordinates = Column(Geometry('POINT'), nullable=False)
    x_length = Column(REAL, nullable=False)
    y_length = Column(REAL, nullable=False)
    z_length = Column(REAL, nullable=False)

    card_count = Column(INTEGER, nullable=False)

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


class CardStatus(db.Model):
    __tablename__ = 'card_statuses'
    id = Column(INTEGER, primary_key=True, nullable=False)

    struct_id = Column(INTEGER, nullable=False)
    card_id = Column(INTEGER, nullable=False)

    x_coordinate = Column(DOUBLE, nullable=False)
    y_coordinate = Column(DOUBLE, nullable=False)
    z_coordinate = Column(DOUBLE, nullable=False)

    is_active = Column(BOOLEAN, nullable=False)

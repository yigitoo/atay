# THIS FILE IS JUST FOR ADMINS AND WILL BE PRIVATE

from database import (
    User,
    db
)

from server import app
from utils import setup_logger
from mylogger import logger

import uuid

from werkzeug.security import generate_password_hash

setup_logger()

name = input("Full name of new user: ")
email = input("Email of new user: ")
password = input("Password for new user: ")

user = User.query.filter_by(
    email=email
).first()

if not user:
    # database ORM object
    user = User(
        user_id=str(uuid.uuid4()),
        name=name,
        email=email,
        password=generate_password_hash(password),
    )
    # insert user
    db.session.add(user)
    db.session.commit()

    logger.info('/signup: A new admin was added to the system. User: ' +
                '%s | %s ' % (name, email)
                )
else:
    # returns 202 if user already exists
    logger.info('/signup: User already exists. Mail: %s .' % email)


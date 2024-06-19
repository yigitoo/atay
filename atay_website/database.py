from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import sqlalchemy as sa

from dotenv import load_dotenv
from os import getenv as env
load_dotenv()

SQLALCHEMY_DATABASE_URL: str = sa.URL.create(
    env("DIALECT") + '+' + env("DRIVER"),
    username=env('USERNAME'),
    password=env('PASSWORD'),
    host=env('HOST'),
    port=env('PORT'),
    database=env('DB_NAME')
)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

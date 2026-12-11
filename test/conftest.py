
from fastapi.testclient import TestClient
import pytest
from app.student import app
from app import schemas
from app.config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app.database import get_db, Base
from app.oauth2 import create_token
from app import models
from alembic.config import command

SQLALCHEMY_DATABASE_URL = f'postgresql://{settings.DATABASE_USERNAME}:{settings.DATABASE_PASSWORD}@{settings.DATABASE_HOSTNAME}:{settings.DATABASE_PORT}/{settings.DATABASE_NAME}_test'

Engine = create_engine(SQLALCHEMY_DATABASE_URL)

TestingSessionlocal = sessionmaker(autoflush=False, autocommit = False, bind= Engine)

Base.metadata.create_all(bind = Engine)


def override_get_db():

    db = TestingSessionlocal()

    try:
        yield db
    finally:
        db.close()
        


app.dependency_overrides[get_db] = override_get_db



@pytest.fixture(scope="module")
def session():

    Base.metadata.drop_all(bind = Engine)
    Base.metadata.create_all(bind = Engine)
    db = TestingSessionlocal()

    try:
        yield db
    finally:
        db.close()
        



@pytest.fixture(scope="module")
def client(session):
    def override_get_db():


        try:
            yield session
        finally:
            session.close()
        
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)





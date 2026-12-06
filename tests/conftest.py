import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"

import pytest

from app import models  # noqa: F401
from app.database import Base, engine


@pytest.fixture(autouse=True)
def fresh_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

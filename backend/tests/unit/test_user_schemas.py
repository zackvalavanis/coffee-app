import pytest
from app.schemas.user import UserCreate
from pydantic import ValidationError


def test_user_create_valid():
    user = UserCreate(name="Test", email="Test@email.com", password="secret123")

    assert user.email == "Test@email.com"


def test_user_create_rejects_bad_email():
    with pytest.raises(ValidationError):
        UserCreate(name="Test", email="Not_an_email", password="secret123")

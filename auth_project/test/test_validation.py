import pytest
from auth_module.validation import UserSchema

def test_valid_user():
    user = UserSchema(username='usuario1', password='Password123')
    assert user.username == 'usuario1'
    assert user.password == 'Password123'

def test_invalid_username():
    with pytest.raises(ValueError):
        UserSchema(username='usr', password='Password123')

def test_invalid_password():
    with pytest.raises(ValueError):
        UserSchema(username='usuario1', password='short')

from auth_module.jwt_manager import create_token, verify_token

def test_jwt_flow():
    token = create_token('usuario1')
    assert verify_token(token) == 'usuario1'
    assert verify_token('invalidtoken') is None

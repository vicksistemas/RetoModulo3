from auth_module.hashing import hash_password, verify_password

def test_hash_and_verify():
    password = 'Password123'
    hashed = hash_password(password)
    assert verify_password(password, hashed)
    assert not verify_password('wrongpass', hashed)

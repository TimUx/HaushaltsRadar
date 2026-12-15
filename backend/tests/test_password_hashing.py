import bcrypt

from app.core.security import hash_password, verify_password


def test_long_password_is_truncated_like_before():
    password = "ä" * 100  # 200 bytes, above the 72-byte bcrypt limit
    hashed = hash_password(password)
    assert verify_password(password, hashed)
    assert not verify_password("ä" * 35, hashed)


def test_hash_made_by_older_bcrypt_still_verifies():
    password = "x" * 72 + "ignored-by-bcrypt"
    legacy = bcrypt.hashpw(password.encode()[:72], bcrypt.gensalt()).decode()
    assert verify_password(password, legacy)


def test_short_password_round_trip():
    hashed = hash_password("geheim123")
    assert verify_password("geheim123", hashed)
    assert not verify_password("geheim124", hashed)

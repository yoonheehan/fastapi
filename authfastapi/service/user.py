import os

import bcrypt


if os.getenv("CRYPTID_UNIT_TEST"):
    from fake import user as data
else:
    from data import user as data

# --- 새로운 인증 관련 코드

# SECRET_KEY는 반드시 바꾸고 배표해야 한다!
SECRET_KEY = "keep-it-secret-keep-it-safe"
ALGORISM = "HS256"


def verify_password(plain: str, hash: str) -> bool:
    """plain을 해시 값과, 데이터베이스의 hash 값과 비교한다"""
    password_bytes = plain.encode("utf-8")
    hash_bytes = hash.encode("utf-8")
    is_valid = bcrypt.checkpw(password_bytes, hash_bytes)
    return is_valid


def get_hash(plain: str) -> str:
    """plain의 해시값을 반환한다."""
    password_bytes = plain.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password_bytes, salt)
    return hashed_password.decode("utf-8")

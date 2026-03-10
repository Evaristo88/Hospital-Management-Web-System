"""
Reusable encryption helpers for sensitive clinical or billing fields.

Implementation notes:
- Uses Fernet symmetric encryption for encrypted-at-rest application layer fields.
- Encryption key must be rotated and stored in an HSM or secrets manager in production.
- This mechanism complements, not replaces, database-level encryption.
"""

from cryptography.fernet import Fernet, InvalidToken
from django.conf import settings


def get_fernet() -> Fernet:
    return Fernet(settings.DATA_ENCRYPTION_KEY.encode("utf-8"))


def encrypt_text(value: str) -> str:
    return get_fernet().encrypt(value.encode("utf-8")).decode("utf-8")


def decrypt_text(value: str) -> str:
    try:
        return get_fernet().decrypt(value.encode("utf-8")).decode("utf-8")
    except InvalidToken:
        return ""

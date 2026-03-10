from django.db import models

from .encryption import decrypt_text, encrypt_text


class EncryptedTextField(models.TextField):
    """
Text field encrypted at application layer.

Used for highly sensitive fields such as diagnosis notes and insurance references.
"""

    def from_db_value(self, value, _expression, _connection):
        if value is None:
            return value
        return decrypt_text(value)

    def to_python(self, value):
        if value is None:
            return value
        return value

    def get_prep_value(self, value):
        if value is None or value == "":
            return value
        return encrypt_text(value)

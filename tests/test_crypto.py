import os

# from app_logger.applogger import AppLogger
from faker import Faker

# import pytest
from src.pqep.pqep import PostQuantum


def test_round_trip():
    fake = Faker("la")

    nonce = os.urandom(12)
    private_key, public_key = PostQuantum.make_key_pair()

    plain_string = fake.sentence()
    plain_text = plain_string.encode("utf-8")

    encrypted_message = PostQuantum.encrypt(plain_text, public_key, nonce)

    decrypted_message = PostQuantum.decrypt(
        encrypted_message, private_key, public_key, nonce
    )

    decrypted_text = decrypted_message.decode("utf-8")
    assert plain_string == decrypted_text

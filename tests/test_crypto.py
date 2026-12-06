from faker import Faker

# import pytest
from src.pqep.pqep import PostQuantum


def test_cypher_round_trip():
    fake = Faker("la")

    private_key, public_key = PostQuantum.make_key_pair()

    plain_string = fake.sentence()
    plain_text = plain_string.encode("utf-8")

    # Test round-trip
    payload = PostQuantum.encrypt_message(public_key, plain_text)
    decrypted = PostQuantum.decrypt_message(private_key, payload)
    assert decrypted == plain_text


def test_storage_round_trip():
    private_key, public_key = PostQuantum.make_key_pair()

    private_pem, public_pem = PostQuantum.serialize(private_key, public_key)

    private_key_2, public_key_2 = PostQuantum.deserialize(private_pem, public_pem)

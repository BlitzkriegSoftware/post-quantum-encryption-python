import pytest
from src.pqep.pqep import PostQuantum


def test_symmertric():
    pass


def test_get_key_pair():
    (private_key, public_key) = PostQuantum.make_key_pair()
    assert private_key is not None
    assert public_key is not None
    print(private_key)
    print(public_key)

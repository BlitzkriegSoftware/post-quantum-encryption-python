import os

# import pytest
from src.pqep.pqep import PostQuantum

# from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def test_get_key_pair():
    (private_key, public_key) = PostQuantum.make_key_pair()
    assert private_key is not None
    assert public_key is not None
    print(private_key)
    print(public_key)


def test_symmertric():
    (private_key, public_key) = PostQuantum.make_key_pair()
    # 2. Sender encapsulates a fresh 32-byte shared secret using the public key
    # Note: returns (shared_secret, ciphertext)
    shared_secret_sender, ciphertext_kem = public_key.encapsulate()

    # 3. Sender encrypts the actual data using AES-256-GCM and the shared secret
    nonce = os.urandom(12)
    aesgcm = AESGCM(shared_secret_sender)
    encrypted_message = aesgcm.encrypt(nonce, b"Sensitive data", None)

    # --- Transmit ciphertext_kem, nonce, and encrypted_message to Receiver ---

    # 4. Receiver decapsulates the shared secret using their private key
    shared_secret_receiver = private_key.decapsulate(ciphertext_kem)

    # 5. Receiver decrypts the message
    aesgcm_receiver = AESGCM(shared_secret_receiver)
    decrypted_message = aesgcm_receiver.decrypt(nonce, encrypted_message, None)

    assert decrypted_message == b"Sensitive data"

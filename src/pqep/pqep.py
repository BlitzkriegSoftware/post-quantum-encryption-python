import os
from cryptography.hazmat.primitives.asymmetric import mlkem
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class PostQuantum:
    @staticmethod
    def make_key_pair():
        # 1. Receiver generates an ML-KEM key pair
        private_key = mlkem.MLKEM768.generate()  # pyright: ignore[reportAttributeAccessIssue]
        public_key = private_key.public_key()
        return (private_key, public_key)

    @staticmethod
    def example(private_key, public_key):
        # 2. Sender encapsulates a fresh 32-byte shared secret using the public key
        ciphertext_kem, shared_secret_sender = public_key.encapsulate()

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

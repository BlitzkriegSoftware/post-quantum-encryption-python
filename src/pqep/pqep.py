import os

from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class PostQuantum:
    @staticmethod
    def make_key_pair():
        # 1. Receiver generates an ML-KEM key pair
        private_key = MLKEM768PrivateKey.generate()
        public_key = private_key.public_key()
        return (private_key, public_key)

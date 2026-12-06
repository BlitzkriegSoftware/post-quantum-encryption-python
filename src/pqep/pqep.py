from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.mlkem import (
    MLKEM768PrivateKey,
    MLKEM768PublicKey,
)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class PostQuantum:
    """
    Post Quantum Cryptographic Helper
    """

    @staticmethod
    def make_key_pair() -> tuple[MLKEM768PrivateKey, MLKEM768PublicKey]:
        """
        Makes a private public MLKEM768PrivateKey key pair

        Returns:
            tuple(private,public) - key pair
        """
        # 1. Receiver generates an ML-KEM key pair
        private_key = MLKEM768PrivateKey.generate()
        public_key = private_key.public_key()
        return (private_key, public_key)

    @staticmethod
    def serialize(
        private_key: MLKEM768PrivateKey, public_key: MLKEM768PublicKey
    ) -> tuple[str, str]:
        """
        PEM Friendly Key Serialization for storage into key vault

         Args:
             private_key (_type_): PEM String
             public_key (_type_): PEM String

         Returns:
             tuple[str,str] private, public keys in PEM format
        """
        # or swap in serialization.BestAvailableEncryption(b"your-passphrase") for an extra layer.
        private_pem: str = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        ).decode("utf-8")

        public_pem: str = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("utf-8")

        return (private_pem, public_pem)

    @staticmethod
    def deserialize(
        private_pem: str, public_pem: str
    ) -> tuple[MLKEM768PrivateKey, MLKEM768PublicKey]:
        """
        Deserialize keys from key vault back into usable keys

        Args:
            private_pem (str): PEM String
            public_pem (str): PEM String

        Returns:
            tuple[MLKEM768PrivateKey, MLKEM768PublicKey]: Ready to use keys
        """
        loaded_private_key = serialization.load_pem_private_key(
            private_pem.encode("utf-8"),
            password=None,  # Pass bytes password here if encrypted
        )
        loaded_public_key = serialization.load_pem_public_key(
            public_pem.encode("utf-8"),
        )

        # Verify types and round-trip functionality
        assert isinstance(loaded_private_key, MLKEM768PrivateKey)
        assert isinstance(loaded_public_key, MLKEM768PublicKey)

        shared_secret, ciphertext = loaded_public_key.encapsulate()
        assert loaded_private_key.decapsulate(ciphertext) == shared_secret

        return (loaded_private_key, loaded_public_key)

    @staticmethod
    def encrypt(
        plain_text: bytes, public_key: MLKEM768PublicKey, nonce: bytes
    ) -> bytes:
        """
        Encrypt some bytes

        Args:
            plain_text (bytes): thing to encrypt
            public_key (MLKEM768PublicKey): public key
            nonce (bytes): nonce (same value must be used to decrypt)
                -> os.urandom(12)

        Returns:
            bytes: encrypted
        """
        shared_secret_sender, _ = public_key.encapsulate()
        aesgcm = AESGCM(shared_secret_sender)
        encrypted_message = aesgcm.encrypt(nonce, plain_text, None)
        return encrypted_message

    @staticmethod
    def decrypt(
        encrypted_message: bytes,
        private_key: MLKEM768PrivateKey,
        public_key: MLKEM768PublicKey,
        nonce: bytes,
    ) -> bytes:
        """
        Decrypt bytes

        Args:
            encrypted_message (bytes): Previously encrypted message
            private_key (MLKEM768PrivateKey): private key
            nonce (bytes): nonce (same value must be used to encrypt)
                -> os.urandom(12)
        Returns:
            bytes: decrypted
        """
        # public_key = private_key.public_key()
        _, ciphertext_kem = public_key.encapsulate()
        shared_secret_receiver = private_key.decapsulate(ciphertext_kem)
        aesgcm_receiver = AESGCM(shared_secret_receiver)
        decrypted_message = aesgcm_receiver.decrypt(nonce, encrypted_message, None)
        return decrypted_message

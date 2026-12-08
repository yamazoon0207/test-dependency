from cryptography.fernet import Fernet


def make_key() -> bytes:
    return Fernet.generate_key()

from cryptography.fernet import Fernet
import os
import hashlib
import getpass

KEY_FILE = os.path.expanduser("~/.local/share/pyssword/key.key")
MASTER_FILE = os.path.expanduser("~/.local/share/pyssword/master.key")


def generateKey():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as keyFile:
        keyFile.write(key)


def loadKey():
    if not os.path.exists(KEY_FILE):
        generateKey()
    return open(KEY_FILE, "rb").read()


def _hashPassword(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        100_000
    )


def setupMasterPassword():
    print("[*] No master password found. Setting one up.")
    pwd = getpass.getpass("Create master password: ")
    confirm = getpass.getpass("Confirm master password: ")

    if pwd != confirm:
        print("[!] Passwords do not match.")
        exit(1)

    salt = os.urandom(16)
    pwdHash = _hashPassword(pwd, salt)

    with open(MASTER_FILE, "wb") as f:
        f.write(salt + pwdHash)

    print("[*] Master password set.")


def verifyMasterPassword():
    if not os.path.exists(MASTER_FILE):
        setupMasterPassword()

    data = open(MASTER_FILE, "rb").read()
    salt = data[:16]
    storedHash = data[16:]

    pwd = getpass.getpass("Enter master password: ")
    checkHash = _hashPassword(pwd, salt)

    if checkHash != storedHash:
        print("[!] Invalid master password.")
        exit(1)


def encrypt(password, key):
    return Fernet(key).encrypt(password.encode())


def decrypt(encryptedPwd, key):
    return Fernet(key).decrypt(encryptedPwd).decode()


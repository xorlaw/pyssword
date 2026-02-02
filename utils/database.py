import sqlite3
import os
from utils.cryptography import encrypt, decrypt, loadKey

DATA_DIR = os.path.expanduser("~/.local/share/pyssword")
DB_PATH = os.path.join(DATA_DIR, "passwords.db")


def getConnection():
    os.makedirs(DATA_DIR, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def createDatabase():
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute(
        '''CREATE TABLE IF NOT EXISTS passwords (
               id INTEGER PRIMARY KEY,
               serviceName TEXT NOT NULL,
               username TEXT NOT NULL,
               password BLOB NOT NULL
        )'''
    )
    conn.commit()
    conn.close()


def addPassword(service, username, password):
    conn = getConnection()
    cursor = conn.cursor()
    encryptedPwd = encrypt(password, loadKey())
    cursor.execute(
        'INSERT INTO passwords (serviceName, username, password) VALUES (?, ?, ?)',
        (service, username, encryptedPwd)
    )
    conn.commit()
    conn.close()


def getPassword(service, username):
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute(
        'SELECT password FROM passwords WHERE serviceName = ? AND username = ?',
        (service, username)
    )
    result = cursor.fetchone()
    conn.close()
    return decrypt(result[0], loadKey()) if result else None


def updatePassword(service, username, newPassword):
    conn = getConnection()
    cursor = conn.cursor()
    encryptedPwd = encrypt(newPassword, loadKey())
    cursor.execute(
        'UPDATE passwords SET password = ? WHERE serviceName = ? AND username = ?',
        (encryptedPwd, service, username)
    )
    conn.commit()
    conn.close()


def deletePassword(service, username):
    conn = getConnection()
    cursor = conn.cursor()
    cursor.execute(
        'DELETE FROM passwords WHERE serviceName = ? AND username = ?',
        (service, username)
    )
    conn.commit()
    conn.close()


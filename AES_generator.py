from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import os


def encrypt_aes(plain_text, KEY):
    iv = os.urandom(16)
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(pad(plain_text.encode(), 16))
    return iv + ciphertext

def decrypt_aes(data, KEY):
    iv = data[:16]
    ciphertext = data[16:]
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ciphertext), 16).decode()


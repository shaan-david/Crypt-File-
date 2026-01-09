#!/usr/bin/env python3

import os
import base64
import hashlib
from getpass import getpass
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import PBKDF2

BLOCK_SIZE = 16
KEY_LEN = 32
ITERATIONS = 100000

def banner():
    print("""
 ██████╗██████╗ ██╗   ██╗██████╗ ████████╗
██╔════╝██╔══██╗╚██╗ ██╔╝██╔══██╗╚══██╔══╝
██║     ██████╔╝ ╚████╔╝ ██████╔╝   ██║   
██║     ██╔══██╗  ╚██╔╝  ██╔═══╝    ██║   
╚██████╗██║  ██║   ██║   ██║        ██║   
 ╚═════╝╚═╝  ╚═╝   ╚═╝   ╚═╝        ╚═╝   

      CRYPT-GUARD | Linux Encryption Tool
""")

def derive_key(password, salt):
    return PBKDF2(password, salt, dkLen=KEY_LEN, count=ITERATIONS)

def pad(data):
    return data + b" " * (BLOCK_SIZE - len(data) % BLOCK_SIZE)

def encrypt_text():
    text = input("Enter text: ").encode()
    password = getpass("Password: ").encode()

    salt = get_random_bytes(16)
    key = derive_key(password, salt)
    cipher = AES.new(key, AES.MODE_CBC)

    encrypted = cipher.encrypt(pad(text))
    result = base64.b64encode(salt + cipher.iv + encrypted).decode()

    print("\nEncrypted Text:\n", result)

def decrypt_text():
    data = base64.b64decode(input("Enter encrypted text: "))
    password = getpass("Password: ").encode()

    salt, iv, ciphertext = data[:16], data[16:32], data[32:]
    key = derive_key(password, salt)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(ciphertext).rstrip()

    print("\nDecrypted Text:\n", decrypted.decode())

def encrypt_file():
    file = input("File path: ")
    password = getpass("Password: ").encode()

    with open(file, "rb") as f:
        data = f.read()

    salt = get_random_bytes(16)
    key = derive_key(password, salt)
    cipher = AES.new(key, AES.MODE_CBC)

    encrypted = cipher.encrypt(pad(data))
    out = file + ".enc"

    with open(out, "wb") as f:
        f.write(salt + cipher.iv + encrypted)

    print(f"[+] File encrypted: {out}")

def decrypt_file():
    file = input("Encrypted file path: ")
    password = getpass("Password: ").encode()

    with open(file, "rb") as f:
        data = f.read()

    salt, iv, ciphertext = data[:16], data[16:32], data[32:]
    key = derive_key(password, salt)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(ciphertext).rstrip()

    out = file.replace(".enc", ".dec")
    with open(out, "wb") as f:
        f.write(decrypted)

    print(f"[+] File decrypted: {out}")

def main():
    while True:
        banner()
        print("""
[1] Encrypt Text
[2] Decrypt Text
[3] Encrypt File
[4] Decrypt File
[5] Exit
""")
        ch = input("Select option: ")

        if ch == "1":
            encrypt_text()
        elif ch == "2":
            decrypt_text()
        elif ch == "3":
            encrypt_file()
        elif ch == "4":
            decrypt_file()
        elif ch == "5":
            exit()
        else:
            print("Invalid option")

        input("\nPress Enter to continue...")

main()

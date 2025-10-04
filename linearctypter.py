# -*- coding: utf-8 -*-
"""
Created on Sat Sep 27 13:30:11 2025

@author: chr
"""

#import pycryptodomex  #pycryptodomex
#https://leemendelowitz.github.io/blog/how-does-python-find-packages.html
#import sys, os, imp
#import sys
import sys, os
print( '\n'.join(sys.path))
#cryptodirect=
#hi = imp.load_source('hi', my_module_file)
import numpy

#from cryptography.fernet import Fernet

#key = Fernet.generate_key()

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import base64
import struct

import zlib

def int_to_bytes(i, length=4):
    """Konvertiert eine Ganzzahl in ein Byte-Array (Big-Endian)."""
    return i.to_bytes(length, byteorder='big')

def construct_tdes_key(key1A1, key1A2, key1B1, key1B2):
    """Erstellt den TDES-Schlüssel aus vier 32-Bit-Ganzzahlen."""
    key1A = int_to_bytes(key1A1) + int_to_bytes(key1A2)
    key1B = int_to_bytes(key1B1) + int_to_bytes(key1B2)
    # TDES-Schlüssel ist key1A + key1B (16 Bytes)
    return key1A + key1B

def tdes_encrypt(plaintext, key):
    """Verschlüsselt Klartext mit TDES (ECB-Modus)."""
    # TDES im ECB-Modus
    cipher = Cipher(
        algorithms.TripleDES(key),
        modes.ECB(),
        backend=default_backend()
    )
    encryptor = cipher.encryptor()
    # Padding auf 8 Bytes (Blockgröße von TDES)
    padder = padding.PKCS7(64).padder()
    padded_plaintext = padder.update(plaintext) + padder.finalize()
    ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()
    return ciphertext

def encrypt_password_token(password, iKey2, key1A1, key1A2, key1B1, key1B2):
    """Verschlüsselt das Passwort-Token gemäß der JavaScript-Logik."""
    # Erstelle das Passwort-Token
    sPasswordToken = f"{password}+{iKey2}"
    sPasswordToken = sPasswordToken.ljust(32)[:32]  # Auf 32 Zeichen kürzen
    print(sPasswordToken)
    # In Bytes umwandeln (UTF-8)
    password_token_bytes = sPasswordToken.encode('utf-8')
    # Berechne iPasswordToken (CRC32-Logik hier nicht implementiert)
    iPasswordToken = 0  # Ersetze mit MakeCRC32(String2UTF8(sPasswordToken)) ^ iKey2
    #iPasswordToken =zlib.crc32(String2UTF8(sPasswordToken))^ iKey2
    #utF8sPasswordtoken=sPasswordToken.encode('utf-8')
    password_token_bytes = sPasswordToken.encode('utf-8')
    iPasswordToken =zlib.crc32(password_token_bytes)^ iKey2
    print("sPasswordtoken",sPasswordToken)
    print("utf8Passwordtoken",password_token_bytes)
    # Berechne iServerChallengeToken
    iServerChallengeToken = (key1A1 ^ key1A2 ^ key1B1 ^ key1B2 ^ iKey2) & 0xFFFFFFFF
    # Erstelle den TDES-Schlüssel
    tdes_key = construct_tdes_key(key1A1, key1A2, key1B1, key1B2)
    # Verschlüssle das Passwort-Token
    encrypted_token = tdes_encrypt(password_token_bytes, tdes_key)
    # Gib das verschlüsselte Token und die Tokens zurück
    return encrypted_token, iPasswordToken, iServerChallengeToken

# Beispielaufruf:
key1A1 = 4192780451#0x12345678  # Ersetze mit den tatsächlichen Werten
key1A2 = 2792847961#0x9ABCDEF0
key1B1 = 4112042115#0xFEDCBA98
key1B2 = 338305580#0x76543210
iRef = 4294967291#0x11223344
iKey2 = 1381495071#0x55667788

password = ""  # Leeres Passwort

encrypted_token, iPasswordToken, iServerChallengeToken = encrypt_password_token(
    password, iKey2, key1A1, key1A2, key1B1, key1B2
)

print("Verschlüsseltes Token (hex):", encrypted_token.hex())

print("iPasswordToken:", iPasswordToken)
print("iServerChallengeToken:", iServerChallengeToken)


# s = "Hello 🌍"
# utf8_bytes = s.encode('utf-8')  # Returns a bytes object
# byte_array = list(utf8_bytes)   # Optional: to mimic JavaScript array of ints
# print(byte_array)  # [72, 101, 108, 108, 111, 32, 240, 159, 140, 141]


# utf8_byte_array = [72, 101, 108, 108, 111, 32, 240, 159, 140, 141]
# utf8_bytes = bytes(utf8_byte_array)
# s = utf8_bytes.decode('utf-8')
# print(s)  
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
    # In Bytes umwandeln (UTF-8)
    password_token_bytes = sPasswordToken.encode('utf-8')
    # Berechne iPasswordToken (CRC32-Logik hier nicht implementiert)
    iPasswordToken = 0  # Ersetze mit MakeCRC32(String2UTF8(sPasswordToken)) ^ iKey2
    # Berechne iServerChallengeToken
    iServerChallengeToken = (key1A1 ^ key1A2 ^ key1B1 ^ key1B2 ^ iKey2) & 0xFFFFFFFF
    # Erstelle den TDES-Schlüssel
    tdes_key = construct_tdes_key(key1A1, key1A2, key1B1, key1B2)
    # Verschlüssle das Passwort-Token
    encrypted_token = tdes_encrypt(password_token_bytes, tdes_key)
    # Gib das verschlüsselte Token und die Tokens zurück
    return encrypted_token, iPasswordToken, iServerChallengeToken

# Beispielaufruf:
key1A1 = 0x12345678  # Ersetze mit den tatsächlichen Werten
key1A2 = 0x9ABCDEF0
key1B1 = 0xFEDCBA98
key1B2 = 0x76543210
iRef = 0x11223344
iKey2 = 0x55667788

password = ""  # Leeres Passwort

encrypted_token, iPasswordToken, iServerChallengeToken = encrypt_password_token(
    password, iKey2, key1A1, key1A2, key1B1, key1B2
)

print("Verschlüsseltes Token (hex):", encrypted_token.hex())
print("iPasswordToken:", iPasswordToken)
print("iServerChallengeToken:", iServerChallengeToken)

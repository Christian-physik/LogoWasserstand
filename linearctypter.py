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

from cryptography.fernet import Fernet

key = Fernet.generate_key()

import Crypto.Cipher
from Crypto.Cipher import Salsa20
from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad
import base64
import struct

def int_to_bytes(i, length=4):
    """Convert an integer to a byte array (big-endian)."""
    return i.to_bytes(length, byteorder='big')

def construct_tdes_key(key1A1, key1A2, key1B1, key1B2):
    """Construct the TDES key from the four 32-bit integers."""
    # Each key part is 4 bytes (32 bits)
    key1A = int_to_bytes(key1A1) + int_to_bytes(key1A2)
    key1B = int_to_bytes(key1B1) + int_to_bytes(key1B2)
    # TDES key is key1A + key1B (16 bytes total)
    return key1A + key1B

def tdes_encrypt(plaintext, key):
    """Encrypt plaintext using TDES (ECB mode)."""
    cipher = DES3.new(key, DES3.MODE_ECB)
    padded_plaintext = pad(plaintext, 8)  # TDES block size is 8 bytes
    ciphertext = cipher.encrypt(padded_plaintext)
    return ciphertext

def encrypt_password_token(password, iKey2, key1A1, key1A2, key1B1, key1B2):
    """Encrypt the password token as per the JavaScript logic."""
    # Construct the password token
    sPasswordToken = f"{password}+{iKey2}"
    sPasswordToken = sPasswordToken.ljust(32)[:32]  # Ensure it's 32 chars
    # Convert to bytes (UTF-8)
    password_token_bytes = sPasswordToken.encode('utf-8')
    # Calculate CRC32 (placeholder, replace with actual CRC32 logic)
    iPasswordToken = 0  # Replace with MakeCRC32(String2UTF8(sPasswordToken)) ^ iKey2
    # Calculate server challenge token
    iServerChallengeToken = (key1A1 ^ key1A2 ^ key1B1 ^ key1B2 ^ iKey2) & 0xFFFFFFFF
    # Construct the TDES key
    tdes_key = construct_tdes_key(key1A1, key1A2, key1B1, key1B2)
    # Encrypt the password token
    encrypted_token = tdes_encrypt(password_token_bytes, tdes_key)
    # Return the encrypted token and the server challenge token
    return encrypted_token, iPasswordToken, iServerChallengeToken

# Example usage:
key1A1 = 0x12345678  # Replace with actual values
key1A2 = 0x9ABCDEF0
key1B1 = 0xFEDCBA98
key1B2 = 0x76543210
iRef = 0x11223344
iKey2 = 0x55667788

password = ""  # Empty password

encrypted_token, iPasswordToken, iServerChallengeToken = encrypt_password_token(
    password, iKey2, key1A1, key1A2, key1B1, key1B2
)

print("Encrypted Token (hex):", encrypted_token.hex())
print("iPasswordToken:", iPasswordToken)
print("iServerChallengeToken:", iServerChallengeToken)

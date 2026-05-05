# -----------------------------
# Title:
#   UDA Cybersecurity TV1: Part 4.2 AES and RC4 Simulation
# Description:
#   This program simulates the encryption of a message using both AES (in CBC mode) and RC4 stream cipher.
#   It demonstrates the differences in encryption methods and performance between the two algorithms.
#   The program uses the `cryptography` library for AES encryption and a custom implementation for RC4.
# Author:
#   Hector Galdón Montañés and Jaume Ros Font
# -----------------------------

import time
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
import os

# --- RC4 Implementation ---
# Logic: Key Scheduling Algorithm (KSA) and Pseudo-Random Generator Algorithm (PRGA)
def rc4(key, data):
    # KSA: Initialize the state array S
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]
    
    # PRGA: Generate keystream and XOR with data
    i = j = 0
    res = []
    for byte in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        k = S[(S[i] + S[j]) % 256]
        res.append(byte ^ k)
    return bytes(res)

# --- AES Implementation (Supports ECB and CBC) ---
def aes_encrypt(plaintext, key, mode_name="CBC"):
    # AES uses 128-bit blocks
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext) + padder.finalize()
    
    iv = os.urandom(16) # Required for CBC to randomize encryption
    
    if mode_name == "ECB":
        cipher = Cipher(algorithms.AES(key), modes.ECB()) # ECB does not use an IV
    else:
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
        
    encryptor = cipher.encryptor()
    return encryptor.update(padded_data) + encryptor.finalize(), iv

def main():
    key = b"UDA_SECRET_KEY26" # 16 bytes for AES-128
    message = b"This is a secret message for Part 4.2 simulation."

    # Simulation: RC4
    start = time.time()
    rc4_cipher = rc4(key, message)
    rc4_time = time.time() - start
    print(f"RC4 Encrypted: {rc4_cipher.hex()}")

    # Simulation: AES-CBC
    start = time.time()
    aes_cipher, iv = aes_encrypt(message, key, "CBC")
    aes_time = time.time() - start
    print(f"AES-CBC Encrypted: {aes_cipher.hex()}")
    
    print(f"\n[Performance] RC4: {rc4_time:.6f}s | AES-CBC: {aes_time:.6f}s")

if __name__ == "__main__":
    main()
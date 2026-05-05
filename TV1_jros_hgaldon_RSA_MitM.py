# -----------------------------
# Title:
#   UDA Cybersecurity TV1: Part 4.3 Asymmetric System
# Description:
#   This program simulates the encryption and decryption of a message using RSA.
#   It demonstrates the core logic of RSA, including key generation, encryption, decryption, digital signatures, and verification.
#   The program also simulates a man-in-the-middle attack scenario to illustrate the importance of secure key exchange and authentication in asymmetric systems.
# Author:
#   Hector Galdón Montañés and Jaume Ros Font
# -----------------------------

import hashlib
import random

# --- 1. RSA CORE LOGIC (Trapdoor Functions) ---
# Based on Topic 2.3.1 documentation

def get_gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def get_mod_inverse(e, phi):
    # Standard Euclidean Algorithm to find d
    def extended_gcd(a, b):
        if a == 0: return b, 0, 1
        gcd, x1, y1 = extended_gcd(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        return gcd, x, y
    _, d, _ = extended_gcd(e, phi)
    return (d % phi + phi) % phi

def generate_keypair(p, q):
    # 1. n = p * q
    n = p * q
    # 2. Phi(n) = (p-1)*(q-1)
    phi = (p - 1) * (q - 1)
    # 3. Choose e such that gcd(e, phi) = 1
    e = 65537 
    # 4. Calculate d (private key)
    d = get_mod_inverse(e, phi)
    return ((e, n), (d, n))

# --- 2. SECURITY PRIMITIVES ---
# Encryption, Authentication, Integrity, and Non-repudiation

def rsa_encrypt(public_key, plaintext):
    # Encryption: c = m^e mod n
    e, n = public_key
    return [pow(ord(char), e, n) for char in plaintext]

def rsa_decrypt(private_key, ciphertext):
    # Decryption: m = c^d mod n
    d, n = private_key
    return "".join([chr(pow(char, d, n)) for char in ciphertext])

def rsa_sign(private_key, message):
    # Signature: sign the hash of the message with private key
    d, n = private_key
    h = int(hashlib.sha256(message.encode()).hexdigest(), 16) % n
    return pow(h, d, n)

def rsa_verify(public_key, message, signature):
    # Verification: check signature with public key
    e, n = public_key
    h = int(hashlib.sha256(message.encode()).hexdigest(), 16) % n
    return pow(signature, e, n) == h

# --- 3. SYSTEM SIMULATION ---

def main():
    print("--- UdA Cybersecurity TV1: Part 4.3 Asymmetric System ---")
    
    # Primes for key generation
    p, q = 61, 53 
    alice_pub, alice_priv = generate_keypair(p, q)
    bob_pub, bob_priv = generate_keypair(71, 59)
    
    user_msg = input("\nEnter a message Alice wants to send to Bob: ")

    # SCENARIO A: SECURE COMMUNICATION
    print("\n[Scenario 1: Secure Communication]")
    # 1. Encryption (Confidentiality)
    cipher = rsa_encrypt(bob_pub, user_msg)
    # 2. Digital Signature (Authentication, Integrity, Non-repudiation)
    sig = rsa_sign(alice_priv, user_msg)
    
    print(f"Alice sends: Ciphertext + Digital Signature")
    
    # Bob receives and processes
    received_msg = rsa_decrypt(bob_priv, cipher)
    is_valid = rsa_verify(alice_pub, received_msg, sig)
    
    print(f"Bob decrypted: '{received_msg}'")
    print(f"Signature Verified: {is_valid}")

    # SCENARIO B: MAN-IN-THE-MIDDLE ATTACK
    print("\n[Scenario 2: Man-in-the-Middle Attack]")
    mallory_pub, mallory_priv = generate_keypair(79, 67)
    
    print("1. Alice tries to send her public key to Bob.")
    print("2. Mallory intercepts Alice's key and sends HER OWN public key to Bob instead.")
    bob_thinks_is_alice_pub = mallory_pub # Mallory's deception
    
    print("3. Bob encrypts a sensitive reply using Mallory's key, thinking it is Alice's.")
    sensitive_reply = "The secret code is 1234"
    fooled_cipher = rsa_encrypt(bob_thinks_is_alice_pub, sensitive_reply)
    
    print("4. Mallory intercepts the message and decrypts it with her private key.")
    stolen_data = rsa_decrypt(mallory_priv, fooled_cipher)
    print(f"!!! Mallory successfully read the message: '{stolen_data}'")
    
    print("5. Mallory modifies the message and sends it to Alice.")
    modified_msg = "The secret code is 9999"
    final_cipher = rsa_encrypt(alice_pub, modified_msg)
    
    alice_read = rsa_decrypt(alice_priv, final_cipher)
    print(f"Alice received (tampered): '{alice_read}'")

if __name__ == "__main__":
    main()
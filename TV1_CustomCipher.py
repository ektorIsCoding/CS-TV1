# Title:
#   UDA Cybersecurity TV1: Part 4.1 Custom Cipher
# Description:
#   This program implements a custom encryption and decryption scheme combining substitution and transposition ciphers.
#   The user can choose to have a random number of rounds for encryption, and the program simulates a communication scenario between a sender (Alice) and a receiver (Bob).
#   The program ensures that the same key and number of rounds are used for both encryption and decryption to maintain integrity.
# Author:
#   Hector Galdón Montañés and Jaume Ros Font

import math
import random

# --- 1. SUBSTITUTION CIPHER ---
# Logic: Vigenère-style shift based on the key characters
def substitution_cipher(text, key, decrypt=False):
    result = ""
    for i in range(len(text)):
        # Key-based transformation: ordinal value of key characters
        shift = ord(key[i % len(key)])
        if decrypt:
            result += chr((ord(text[i]) - shift) % 256)
        else:
            result += chr((ord(text[i]) + shift) % 256)
    return result

# --- 2. TRANSPOSITION CIPHER ---
# Logic: Columnar transposition to provide diffusion
def transposition_cipher(text, key, decrypt=False):
    cols = len(key)
    rows = math.ceil(len(text) / cols)
    key_order = sorted(range(len(key)), key=lambda k: key[k])
    
    if not decrypt:
        # Padding to fill the grid
        padded_text = text.ljust(rows * cols, chr(0))
        grid = [padded_text[i:i + cols] for i in range(0, len(padded_text), cols)]
        return "".join("".join(row[c] for row in grid) for c in key_order)
    else:
        grid = [['' for _ in range(cols)] for _ in range(rows)]
        idx = 0
        for c in key_order:
            for r in range(rows):
                if idx < len(text):
                    grid[r][c] = text[idx]
                    idx += 1
        return "".join("".join(row) for row in grid).rstrip(chr(0))

# --- 3. CUSTOM COMBINED CIPHER ---
# Applies substitution and transposition across multiple rounds
def custom_encrypt(plaintext, key, rounds):
    data = plaintext
    for _ in range(rounds):
        data = substitution_cipher(data, key)
        data = transposition_cipher(data, key)
    return data

def custom_decrypt(ciphertext, key, rounds):
    data = ciphertext
    for _ in range(rounds):
        # Reverse the rounds: Transposition first, then Substitution
        data = transposition_cipher(data, key, decrypt=True)
        data = substitution_cipher(data, key, decrypt=True)
    return data

# --- 4. COMMUNICATION SIMULATION ---
def main():
    print("--- UDA Cybersecurity TV1: Part 4.1 Custom Cipher ---")
    
    try:
        # User input handling
        user_key = input("Enter a secret key: ")
        if not user_key:
            raise ValueError("Key cannot be empty.")
            
        message = input("Enter message: ")
        
        # Choice for Random Rounds
        choice = input("Do you want a random number of rounds? (y/n): ").lower()
        
        if choice == 'y':
            # Assignment requires at least 2 rounds
            num_rounds = random.randint(2, 10)
            print(f"-> Randomly selected {num_rounds} rounds.")
        else:
            rounds_input = input("Enter number of rounds (minimum 2): ")
            num_rounds = int(rounds_input)
            if num_rounds < 2:
                print("Defaulting to 2 rounds as per assignment requirements.")
                num_rounds = 2
        
        print("\n[Simulation Started]")
        print(f"Sender (Alice) Message: {message}")
        
        # Encryption
        encrypted = custom_encrypt(message, user_key, num_rounds)
        ciphertext_hex = encrypted.encode('utf-16').hex()
        print(f"Ciphertext (Hex): {ciphertext_hex}")
        
        # Decryption (Receiver must use the same number of rounds)
        print(f"\nReceiver (Bob) is decrypting using {num_rounds} rounds...")
        decrypted = custom_decrypt(encrypted, user_key, num_rounds)
        print(f"Decrypted Message: {decrypted}")
        
        # Verification
        if message == decrypted:
            print("\nSUCCESS: Integrity verified.")
        else:
            print("\nFAILURE: Decryption mismatch.")
            
    except ValueError as e:
        print(f"Input Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()  
# -----------------------------
# Title:
#   UDA Cybersecurity TV1: Part 4.4 Hashing & Integrity
# Description:
#   This program demonstrates the use of SHA-256 hashing to ensure data integrity.
#   It computes the hash of specified files, simulates a modification to one of the files and checks if the hash detects the change, illustrating the importance of hashing in cybersecurity.
#   The program uses the `hashlib` library to compute SHA-256 hashes and simulates an integrity challenge by modifying one of the files and comparing the new hash with the original.
# Author:
#   Hector Galdón Montañés and Jaume Ros Font
# -----------------------------

import hashlib
import os

def generate_file_hash(filepath):
    """Generates a SHA-256 hash for a specific file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            # Read file in blocks to handle large files
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except FileNotFoundError:
        return None

def main():
    print("--- UdA Cybersecurity TV1: Part 4.4 Hashing & Integrity ---")
    # Define the files you want to include in your report
    files_to_hash = ["TV1_CustomCipher.py", "TV1_AES_RC4.py", "TV1_RSA_MitM.py"]
    
    hashes = {}
    print("\n[Computed Hashes for Report]")
    for filename in files_to_hash:
        file_hash = generate_file_hash(filename)
        if file_hash:
            hashes[filename] = file_hash
            print(f"File: {filename}\nHash: {file_hash}\n")
    
    # --- Integrity Challenge Simulation ---
    target_file = files_to_hash[0]
    print(f"[Integrity Challenge] Modifying {target_file} to test detection...")
    
    # Append a single space to the file to change its content
    with open(target_file, "a") as f:
        f.write(" ")
        
    new_hash = generate_file_hash(target_file)
    print(f"Original Hash: {hashes[target_file]}")
    print(f"New Hash:      {new_hash}")
    
    if hashes[target_file] != new_hash:
        print("\nALERT: Modification detected! The file integrity has been compromised.")
    else:
        print("\nSUCCESS: No changes detected.")

if __name__ == "__main__":
    main()
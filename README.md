# UDA Cybersecurity TV1: Cryptographic Techniques

This repository contains implementations and demonstrations of various cryptographic techniques as part of the UDA Cybersecurity TV1 assignment. The project covers symmetric and asymmetric encryption, custom ciphers, and hashing for data integrity.

## Overview

The assignment is divided into four main parts:

1. **Custom Cipher** (`TV1_CustomCipher.py`): Implementation of a custom encryption scheme combining substitution and transposition ciphers with multiple rounds.

2. **AES and RC4 Simulation** (`TV1_AES_RC4.py`): Demonstration of AES (CBC mode) and RC4 stream cipher encryption, including performance comparison.

3. **RSA Asymmetric System** (`TV1_RSA_MitM.py`): RSA encryption/decryption, digital signatures, and simulation of a man-in-the-middle attack.

4. **SHA-256 Hashing & Integrity** (`TV1_SHA-256.py`): SHA-256 hash computation for file integrity verification and change detection.

## Files

- `TV1_CustomCipher.py`: Custom cipher implementation with user interaction
- `TV1_AES_RC4.py`: AES and RC4 encryption comparison
- `TV1_RSA_MitM.py`: RSA cryptography and MitM attack simulation
- `TV1_SHA-256.py`: Hashing for data integrity

## Requirements

- Python 3.x
- `cryptography` library (install with `pip install cryptography`)

## Usage

Each Python file can be run independently:

```bash
python TV1_CustomCipher.py
python TV1_AES_RC4.py
python TV1_RSA_MitM.py
python TV1_SHA-256.py
```

### Custom Cipher
- Enter a secret key and message
- Choose between random or specified number of encryption rounds (minimum 2)
- Simulates communication between Alice (sender) and Bob (receiver)

### AES and RC4
- Demonstrates encryption of a sample message using both algorithms
- Shows performance differences between block and stream ciphers

### RSA System
- Generates RSA key pairs
- Demonstrates encryption, decryption, and digital signatures
- Simulates a man-in-the-middle attack scenario

### SHA-256 Integrity
- Computes hashes for the other Python files
- Simulates file modification and integrity checking

## Authors

- Hector Galdón Montañés
- Jaume Ros Font
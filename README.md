# Human Credential Locker

A **Privacy-Preserving Biometric Authentication System** implementing state-of-the-art techniques for secure biometric data handling.

## Overview

This project demonstrates how to build a biometric authentication system that **never stores or processes raw biometric data**. Instead, it uses multiple cryptographic techniques to ensure:

- **Irreversibility**: Original biometric cannot be recovered
- **Revocability**: Compromised credentials can be replaced
- **Unlinkability**: Different templates for different applications
- **Confidentiality**: Data encrypted at all times
- **Distributed Trust**: No single point of failure

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    HUMAN CREDENTIAL LOCKER                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐         │
│   │ Cancellable │   │   Crypto    │   │ Homomorphic │         │
│   │ Biometrics  │   │   Hashing   │   │ Encryption  │         │
│   └──────┬──────┘   └──────┬──────┘   └──────┬──────┘         │
│          │                 │                 │                 │
│          └─────────────────┼─────────────────┘                 │
│                            ▼                                   │
│                   ┌─────────────────┐                          │
│                   │ Shamir Secret   │                          │
│                   │ Sharing         │                          │
│                   └────────┬────────┘                          │
│                            ▼                                   │
│                   ┌─────────────────┐                          │
│                   │ Secure Storage  │                          │
│                   └─────────────────┘                          │
└─────────────────────────────────────────────────────────────────┘
```

## Features

### 1. Cancellable Biometrics
Transform biometric features into protected templates that can be revoked and reissued.

- **BioHashing**: Random projection with binarization
- **Bloom Filter**: Probabilistic data structure
- **Index-of-Maximum (IoM)**: Locality-preserving hashing

### 2. Cryptographic Hashing
One-way functions for template protection.

- BLAKE2b/SHA3 with salting
- Argon2id for key derivation (memory-hard)
- HMAC for integrity verification

### 3. Homomorphic Encryption
Perform matching on encrypted templates.

- Paillier cryptosystem (additive HE)
- TenSEAL/CKKS support (full HE, optional)

### 4. Shamir's Secret Sharing
Distribute encryption keys across multiple parties.

- (k, n) threshold scheme
- Information-theoretic security
- Fault tolerance

## Installation

```bash
# Clone the repository


# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

```python
from human_credential_locker import HumanCredentialLocker
import numpy as np

# Initialize the system
locker = HumanCredentialLocker(
    template_dim=256,
    num_key_shares=5,
    key_threshold=3,
    transform_type="biohash",
    matching_threshold=0.7
)

# Simulate biometric capture (replace with actual biometric)
biometric = np.random.randn(512)

# Enroll user
success, message, key_shares = locker.enroll_user(
    "alice",
    biometric,
    {"department": "Engineering"}
)

# Authenticate
result = locker.authenticate("alice", biometric)
print(f"Success: {result.success}, Confidence: {result.confidence}")
```

## Running the Demo

```bash
# Run complete demonstration
python demo.py

# Run individual module demos
python -m human_credential_locker.core.cancellable_biometrics
python -m human_credential_locker.core.crypto_hash
python -m human_credential_locker.core.homomorphic
python -m human_credential_locker.core.shamir
```

## Project Structure

```
human_credential_locker/
├── __init__.py              # Package initialization
├── demo.py                  # Interactive demonstration
├── requirements.txt         # Dependencies
├── README.md               # This file
│
├── core/                   # Core cryptographic modules
│   ├── __init__.py
│   ├── cancellable_biometrics.py   # Template transformations
│   ├── crypto_hash.py              # Hashing and key derivation
│   ├── homomorphic.py              # Homomorphic encryption
│   ├── shamir.py                   # Secret sharing
│   └── credential_locker.py        # Main integration class
│
└── storage/               # Data persistence
    ├── __init__.py
    └── database.py        # Encrypted storage
```

## Security Analysis

| Attack Vector | Protection Mechanism |
|---------------|---------------------|
| Database breach | Only encrypted/transformed templates stored |
| Replay attack | Cancellable templates can be revoked |
| Server compromise | Keys distributed via Shamir's scheme |
| Brute force | Computationally infeasible transformations |
| Template linkage | Different keys produce unlinkable templates |

## Academic References

1. **Cancellable Biometrics**:
   - Ratha, N.K., et al. "Generating cancelable fingerprint templates." IEEE TPAMI, 2007.
   - Jin, A.T.B., et al. "Biohashing: Two factor authentication." Pattern Recognition, 2004.

2. **Homomorphic Encryption**:
   - Paillier, P. "Public-key cryptosystems based on composite degree residuosity classes." EUROCRYPT, 1999.
   - Cheon, J.H., et al. "Homomorphic encryption for arithmetic of approximate numbers." ASIACRYPT, 2017.

3. **Secret Sharing**:
   - Shamir, A. "How to share a secret." Communications of the ACM, 1979.

4. **Biometric Template Protection**:
   - Jain, A.K., et al. "Biometric template security." EURASIP, 2008.
   - ISO/IEC 24745:2022 - Biometric template protection

## Limitations & Future Work

### Current Limitations
- Paillier HE is computationally expensive for large templates
- BioHashing requires secure key storage on user device
- Demo uses simulated biometrics (not real sensors)

### Future Enhancements
- Integration with actual biometric sensors
- GPU acceleration for HE operations
- Multi-modal biometric fusion
- Federated learning for template update

## License

MIT License - See LICENSE file for details.

## Contributing

Contributions are welcome! Please read CONTRIBUTING.md for guidelines.

## Author

 Name: Jajimoggala lavanya
Final Year Project - Vignan's Institue of Engineering for Women

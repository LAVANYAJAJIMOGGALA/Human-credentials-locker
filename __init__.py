"""
Human Credential Locker
=======================
A privacy-preserving biometric authentication system using:
- Cancellable Biometrics
- Cryptographic Hashing
- Homomorphic Encryption
- Shamir's Secret Sharing

Author: [Your Name]
Academic Project - Final Year
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from .core.cancellable_biometrics import CancellableBiometrics
from .core.crypto_hash import BiometricHasher
from .core.homomorphic import HomomorphicEncryption
from .core.shamir import ShamirSecretSharing
from .core.credential_locker import HumanCredentialLocker

__all__ = [
    "CancellableBiometrics",
    "BiometricHasher",
    "HomomorphicEncryption",
    "ShamirSecretSharing",
    "HumanCredentialLocker",
]

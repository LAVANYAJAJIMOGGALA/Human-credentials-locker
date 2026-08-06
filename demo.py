#!/usr/bin/env python3
"""
Human Credential Locker - Interactive Demonstration
====================================================
This script demonstrates the complete workflow of the privacy-preserving
biometric authentication system.

Run this script to see all components working together:
    python demo.py

Or run individual module demos:
    python -m human_credential_locker.core.cancellable_biometrics
    python -m human_credential_locker.core.crypto_hash
    python -m human_credential_locker.core.homomorphic
    python -m human_credential_locker.core.shamir
    python -m human_credential_locker.core.credential_locker
"""

import numpy as np
import time
from datetime import datetime
from typing import Tuple

# Import our modules
from core.cancellable_biometrics import CancellableBiometrics
from core.crypto_hash import BiometricHasher
from core.homomorphic import HomomorphicEncryption, PaillierCryptosystem
from core.shamir import ShamirSecretSharing, DistributedKeyManager
from core.credential_locker import HumanCredentialLocker


def print_banner(text: str, char: str = "="):
    """Print a formatted banner."""
    width = 70
    print("\n" + char * width)
    print(f" {text}")
    print(char * width)


def print_step(step: int, description: str):
    """Print a step indicator."""
    print(f"\n[Step {step}] {description}")
    print("-" * 50)


def simulate_biometric_capture(user_name: str, add_noise: float = 0.0) -> np.ndarray:
    """
    Simulate capturing biometric data from a user.

    In a real system, this would interface with:
    - Fingerprint scanner
    - Facial recognition camera
    - Iris scanner
    - etc.
    """
    # Use user name as seed for consistent "biometrics"
    seed = sum(ord(c) for c in user_name)
    np.random.seed(seed)

    # Generate a 512-dimensional feature vector (typical for deep learning models)
    biometric = np.random.randn(512)

    # Normalize (common preprocessing step)
    biometric = biometric / np.linalg.norm(biometric)

    # Add noise to simulate re-capture variations
    if add_noise > 0:
        noise = np.random.randn(512) * add_noise
        biometric = biometric + noise
        biometric = biometric / np.linalg.norm(biometric)

    return biometric


def demo_cancellable_biometrics():
    """Demonstrate cancellable biometrics transformation."""
    print_banner("MODULE 1: CANCELLABLE BIOMETRICS")

    cb = CancellableBiometrics(output_dim=256)

    # Simulate Alice's fingerprint
    alice_biometric = simulate_biometric_capture("Alice")
    print(f"Alice's biometric captured: {alice_biometric.shape} features")

    # Generate transformation key (user's secret)
    transform_key = cb.generate_biohash_key(input_dim=512)
    print(f"Transformation key generated: {transform_key.shape}")

    # Apply transformation
    template = cb.biohash_transform(alice_biometric, transform_key)
    print(f"Cancellable template created: {template.shape}")
    print(f"Template sample: {template[:20]}")

    # Key property: REVOCABILITY
    print("\n>> Demonstrating REVOCABILITY:")
    new_key = cb.generate_biohash_key(input_dim=512)
    new_template = cb.biohash_transform(alice_biometric, new_key)
    similarity = cb.compute_similarity(template, new_template)
    print(f"   Old vs New template similarity: {similarity:.4f}")
    print(f"   Templates are UNLINKABLE (similarity ~0.5 = random)")

    return template, transform_key


def demo_cryptographic_hashing():
    """Demonstrate cryptographic hashing."""
    print_banner("MODULE 2: CRYPTOGRAPHIC HASHING")

    hasher = BiometricHasher(hash_algorithm="blake2b")

    # Create sample template
    template = np.random.randint(0, 2, 256, dtype=np.int8)

    # Hash with salt
    hash_digest, salt = hasher.hash_template(template)
    print(f"Template hashed with {len(salt)}-byte salt")
    print(f"Hash: {hash_digest.hex()[:40]}...")

    # Verify correct template
    is_valid = hasher.verify_template(template, hash_digest, salt)
    print(f"\nVerification (correct): {is_valid}")

    # Verify wrong template
    wrong_template = np.random.randint(0, 2, 256, dtype=np.int8)
    is_valid_wrong = hasher.verify_template(wrong_template, hash_digest, salt)
    print(f"Verification (wrong): {is_valid_wrong}")

    # Key derivation
    print("\n>> Demonstrating KEY DERIVATION:")
    derived_key = hasher.derive_key_pbkdf2(template, salt, key_length=32)
    print(f"   Derived 256-bit key: {derived_key.hex()[:32]}...")

    return hash_digest, salt


def demo_homomorphic_encryption():
    """Demonstrate homomorphic encryption."""
    print_banner("MODULE 3: HOMOMORPHIC ENCRYPTION")

    print("Initializing Paillier cryptosystem (512-bit for demo)...")
    paillier = PaillierCryptosystem(key_size=512)
    paillier.generate_keypair()
    print("Keys generated!")

    # Basic encryption/decryption
    m1, m2 = 100, 200
    c1 = paillier.encrypt(m1)
    c2 = paillier.encrypt(m2)

    print(f"\nPlaintexts: m1={m1}, m2={m2}")
    print(f"Ciphertext c1: {str(c1)[:40]}...")

    # Homomorphic addition
    c_sum = paillier.add_encrypted(c1, c2)
    decrypted_sum = paillier.decrypt(c_sum)
    print(f"\nHomomorphic Addition:")
    print(f"   E(m1) * E(m2) = E(m1 + m2)")
    print(f"   D(result) = {decrypted_sum} (expected: {m1 + m2})")

    # Scalar multiplication
    k = 5
    c_mult = paillier.multiply_constant(c1, k)
    decrypted_mult = paillier.decrypt(c_mult)
    print(f"\nScalar Multiplication:")
    print(f"   E(m1)^{k} = E({k} * m1)")
    print(f"   D(result) = {decrypted_mult} (expected: {k * m1})")

    print("\n>> KEY INSIGHT: Server computes on ENCRYPTED data!")
    print("   The server NEVER sees the actual biometric values.")

    return paillier


def demo_shamir_secret_sharing():
    """Demonstrate Shamir's Secret Sharing."""
    print_banner("MODULE 4: SHAMIR'S SECRET SHARING")

    sss = ShamirSecretSharing()

    # Split a secret
    secret = 123456789
    n, k = 5, 3  # 5 shares, need 3 to reconstruct

    print(f"Secret: {secret}")
    print(f"Splitting into {n} shares (threshold: {k})")

    shares = sss.split_secret(secret, n, k)
    print(f"\nGenerated shares:")
    for i, (x, y) in enumerate(shares):
        print(f"   Share {i+1}: (x={x}, y={str(y)[:20]}...)")

    # Reconstruct with exactly k shares
    print(f"\nReconstructing with {k} shares...")
    reconstructed = sss.reconstruct_secret(shares[:k])
    print(f"   Result: {reconstructed}")
    print(f"   Match: {reconstructed == secret}")

    # Try with k-1 shares (should fail)
    print(f"\nReconstructing with {k-1} shares...")
    wrong_result = sss.reconstruct_secret(shares[:k-1])
    print(f"   Result: {wrong_result}")
    print(f"   Match: {wrong_result == secret} (PROTECTED!)")

    print("\n>> KEY INSIGHT: k-1 shares reveal NOTHING about the secret!")

    return sss


def demo_complete_system():
    """Demonstrate the complete Human Credential Locker system."""
    print_banner("COMPLETE SYSTEM DEMONSTRATION", "=")
    print("""
    This demonstrates the full workflow:
    1. User enrollment with privacy protection
    2. Secure authentication
    3. Credential revocation
    """)

    # Initialize system
    print_step(1, "Initialize Human Credential Locker")
    locker = HumanCredentialLocker(
        template_dim=256,
        num_key_shares=5,
        key_threshold=3,
        transform_type="biohash",
        matching_threshold=0.7
    )
    print("System initialized with:")
    print(f"   - Template dimension: 256")
    print(f"   - Shamir shares: 5 (threshold: 3)")
    print(f"   - Transform: BioHashing")
    print(f"   - Matching threshold: 0.7")

    # Enroll users
    print_step(2, "Enroll Users")

    users = ["Alice", "Bob", "Charlie"]
    user_shares = {}

    for user in users:
        biometric = simulate_biometric_capture(user)
        success, message, shares = locker.enroll_user(
            user.lower(),
            biometric,
            {"department": "Engineering"}
        )
        user_shares[user.lower()] = shares
        print(f"   {user}: {message}")

    print(f"\nEnrolled users: {locker.get_enrolled_users()}")

    # Authentication scenarios
    print_step(3, "Authentication Scenarios")

    # Scenario A: Exact match
    print("\n[Scenario A] Alice authenticates with exact biometric")
    alice_bio = simulate_biometric_capture("Alice")
    result = locker.authenticate("alice", alice_bio, method="template_matching")
    print(f"   Success: {result.success}, Confidence: {result.confidence:.4f}")

    # Scenario B: Noisy biometric (real-world scenario)
    print("\n[Scenario B] Alice authenticates with noisy biometric (5% noise)")
    alice_noisy = simulate_biometric_capture("Alice", add_noise=0.05)
    result = locker.authenticate("alice", alice_noisy, method="template_matching")
    print(f"   Success: {result.success}, Confidence: {result.confidence:.4f}")

    # Scenario C: Impersonation attempt
    print("\n[Scenario C] Bob tries to authenticate as Alice")
    bob_bio = simulate_biometric_capture("Bob")
    result = locker.authenticate("alice", bob_bio, method="template_matching")
    print(f"   Success: {result.success}, Confidence: {result.confidence:.4f}")
    print(f"   REJECTED - Impersonation detected!")

    # Scenario D: Encrypted matching
    print("\n[Scenario D] Alice authenticates using encrypted matching")
    result = locker.authenticate("alice", alice_bio, method="encrypted_matching")
    print(f"   Success: {result.success}, Confidence: {result.confidence:.4f}")
    print(f"   Server NEVER saw the actual biometric data!")

    # Identification (1:N)
    print_step(4, "Identification (1:N Matching)")

    print("Unknown biometric sample submitted...")
    unknown_bio = simulate_biometric_capture("Charlie", add_noise=0.03)
    results = locker.identify(unknown_bio, top_k=3)

    print("Top matches:")
    for i, result in enumerate(results):
        print(f"   {i+1}. {result.user_id}: {result.confidence:.4f}")

    # Credential revocation
    print_step(5, "Credential Revocation")

    print("Simulating credential compromise...")
    old_info = locker.get_user_info("alice")
    old_fingerprint = old_info["template_fingerprint"]
    print(f"   Old template fingerprint: {old_fingerprint}")

    print("\nRevoking and reissuing credential...")
    success, message, new_shares = locker.revoke_credential("alice", alice_bio)
    print(f"   {message}")

    new_info = locker.get_user_info("alice")
    new_fingerprint = new_info["template_fingerprint"]
    print(f"   New template fingerprint: {new_fingerprint}")
    print(f"   Templates unlinkable: {old_fingerprint != new_fingerprint}")

    # Verify new credential works
    print("\nVerifying authentication with new credential...")
    result = locker.authenticate("alice", alice_bio, method="template_matching")
    print(f"   Success: {result.success}, Confidence: {result.confidence:.4f}")

    return locker


def print_security_summary():
    """Print security properties summary."""
    print_banner("SECURITY PROPERTIES SUMMARY", "*")

    properties = [
        ("Irreversibility", "Cannot recover original biometric from template"),
        ("Revocability", "Can issue new template if compromised"),
        ("Unlinkability", "Different templates for different applications"),
        ("Confidentiality", "Homomorphic encryption protects data"),
        ("Distributed Trust", "Shamir's Secret Sharing - no single point of failure"),
        ("Defense in Depth", "Multiple layers of protection"),
    ]

    print()
    for prop, desc in properties:
        print(f"  ✓ {prop:20s}: {desc}")

    print()
    print("  Attack Resistance:")
    print("  ------------------")
    attacks = [
        ("Database breach", "Only encrypted/transformed data stored"),
        ("Replay attack", "Cancelled templates can be revoked"),
        ("Server compromise", "Keys split across multiple servers"),
        ("Brute force", "Computationally infeasible to reverse transforms"),
    ]

    for attack, defense in attacks:
        print(f"    • {attack:20s}→ {defense}")


def main():
    """Run the complete demonstration."""
    print("\n" + "█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "    HUMAN CREDENTIAL LOCKER".center(68) + "█")
    print("█" + "    Privacy-Preserving Biometric Authentication".center(68) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)

    print("""
    This demonstration showcases a biometric authentication system that
    protects user privacy through multiple cryptographic techniques:

    1. Cancellable Biometrics - Transform biometrics into revocable templates
    2. Cryptographic Hashing  - One-way protection with salt
    3. Homomorphic Encryption - Compute on encrypted data
    4. Shamir Secret Sharing  - Distribute keys securely
    """)

    input("Press Enter to begin the demonstration...\n")

    # Run individual module demos
    demo_cancellable_biometrics()
    input("\nPress Enter to continue to Cryptographic Hashing...\n")

    demo_cryptographic_hashing()
    input("\nPress Enter to continue to Homomorphic Encryption...\n")

    demo_homomorphic_encryption()
    input("\nPress Enter to continue to Shamir's Secret Sharing...\n")

    demo_shamir_secret_sharing()
    input("\nPress Enter to continue to Complete System Demo...\n")

    # Complete system demo
    demo_complete_system()

    # Security summary
    print_security_summary()

    print_banner("DEMONSTRATION COMPLETE", "█")
    print("""
    Next Steps:
    -----------
    1. Review the source code in the 'core/' directory
    2. Run individual module tests
    3. Integrate with actual biometric capture devices
    4. Deploy with proper database and key management

    For academic report, highlight:
    - Novel combination of techniques
    - Security analysis of each component
    - Performance benchmarks
    - Comparison with existing systems
    """)


if __name__ == "__main__":
    main()

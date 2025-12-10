import string
import hashlib
import bcrypt
import pyotp
import qrcode
import math
import time


# SECTION 1: PASSWORD STRENGTH ANALYSIS


def PasswordChecker(password):
    score = 0
    feedback = []
    
    # Common bad passwords list
    common_passwords = [
        "password", "123456", "password123",  "qwerty",
        "welcome", "monkey", "1234567890", "abc123",
        "Password1", "123456789", "welcome123"
    ]
    
    print(f"Analyzing password: {'*' * len(password)}")
    print("-" * 40)
    
    # Length Check (8 and 12 character minimums)
    if len(password) >= 8:
        score += 1
        feedback.append("✓ Meets 8-character minimum (+1 point)")
    else:
        feedback.append("✗ Less than 8 characters (0 points)")
    
    if len(password) >= 12:
        score += 1
        feedback.append("✓ Meets 12-character minimum (+1 point)")
    else:
        feedback.append("✗ Less than 12 characters (0 points)")
    
    # Character Variety Checks (1 point each)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    
    if has_upper:
        score += 1
        feedback.append("✓ Contains uppercase letters (+1 point)")
    else:
        feedback.append("✗ No uppercase letters (0 points)")
    
    if has_lower:
        score += 1
        feedback.append("✓ Contains lowercase letters (+1 point)")
    else:
        feedback.append("✗ No lowercase letters (0 points)")
    
    if has_digit:
        score += 1
        feedback.append("✓ Contains numbers (+1 point)")
    else:
        feedback.append("✗ No numbers (0 points)")
    
    if has_special:
        score += 1
        feedback.append("✓ Contains special symbols (+1 point)")
    else:
        feedback.append("✗ No special symbols (0 points)")
    
    # Common Password Check (penalty)
    if password.lower() in [pwd.lower() for pwd in common_passwords]:
        score -= 2
        feedback.append("⚠️  WARNING: Common/breached password (-2 points)")
    else:
        feedback.append("✓ Not in common password list")
    
    # Display feedback
    for item in feedback:
        print(item)
    
    print("-" * 40)
    print(f"Total Score: {score}/6 points")
    
    # Overall strength assessment
    if score >= 5:
        strength = "STRONG"
    elif score >= 3:
        strength = "MODERATE"
    else:
        strength = "WEAK"
    
    print(f"Password Strength: {strength}")
    
    # Recommendations
    if score < 6:
        print("\nRecommendations:")
        if len(password) < 8:
            print("- Use at least 8 characters")
        if len(password) < 12:
            print("- Consider using 12+ characters for better security")
        if not has_upper:
            print("- Add uppercase letters (A-Z)")
        if not has_lower:
            print("- Add lowercase letters (a-z)")
        if not has_digit:
            print("- Add numbers (0-9)")
        if not has_special:
            print("- Add special symbols (!@#$%^&* etc.)")
        if password.lower() in [pwd.lower() for pwd in common_passwords]:
            print("- Avoid common passwords - be more creative!")
    
    # Calculate Entropy
    pool_size = 0
    if has_lower:
        pool_size += 26
    if has_upper:
        pool_size += 26
    if has_digit:
        pool_size += 10
    if has_special:
        pool_size += len(string.punctuation)
    
    if pool_size > 0:
        entropy = len(password) * math.log2(pool_size)
        print(f"\nPassword Entropy: {entropy:.2f} bits")
        print(f"(Higher is better - aim for 50+ bits)")
    
    return score, strength



# SECTION 2: PASSWORD HASHING METHODS


def hash_with_md5(password):
    """Hash password using MD5 (INSECURE - for demonstration only!)"""
    return hashlib.md5(password.encode()).hexdigest()


def hash_with_sha256(password):
    """Hash password using SHA-256 (INSECURE for passwords - too fast!)"""
    return hashlib.sha256(password.encode()).hexdigest()


def hash_with_bcrypt(password):
    """Hash password using bcrypt (SECURE - recommended!)"""
    # Generate a salt and hash the password
    salt = bcrypt.gensalt(rounds=12)  # 12 rounds is a good balance
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed.decode()


def verify_bcrypt(password, hashed):
    """Verify a password against a bcrypt hash"""
    return bcrypt.checkpw(password.encode(), hashed.encode())


def demo_hashing():
    """Demonstrate different hashing methods"""
    print("\n" + "="*60)
    print("SECTION 2: PASSWORD HASHING DEMONSTRATION")
    print("="*60)
    
    test_password = "MySecurePass123!"
    
    print(f"\nOriginal Password: {test_password}")
    print("-" * 60)
    
    # MD5 Hash
    md5_hash = hash_with_md5(test_password)
    print(f"\nMD5 Hash (INSECURE):")
    print(f"  {md5_hash}")
    print(f"  Length: {len(md5_hash)} characters")
    
    # SHA-256 Hash
    sha256_hash = hash_with_sha256(test_password)
    print(f"\nSHA-256 Hash (INSECURE for passwords):")
    print(f"  {sha256_hash}")
    print(f"  Length: {len(sha256_hash)} characters")
    
    # bcrypt Hash
    bcrypt_hash = hash_with_bcrypt(test_password)
    print(f"\nbcrypt Hash (SECURE):")
    print(f"  {bcrypt_hash}")
    print(f"  Notice: Contains algorithm version, work factor, salt, and hash!")
    
    # Verify bcrypt
    print(f"\nVerifying correct password: {verify_bcrypt(test_password, bcrypt_hash)}")
    print(f"Verifying wrong password: {verify_bcrypt('WrongPass', bcrypt_hash)}")



# SECTION 3: SALT AND PEPPER DEMONSTRATION


def demo_salt_and_pepper():
    """Demonstrate salt and pepper concepts"""
    print("\n" + "="*60)
    print("SECTION 3: SALT AND PEPPER DEMONSTRATION")
    print("="*60)
    
    password = "user123password"
    pepper = "MySecretPepper!2024"  # Stored separately, not in database
    
    # 1. WITHOUT SALT
    print("\n1. Hashing WITHOUT SALT (VULNERABLE to Rainbow Tables):")
    print("-" * 60)
    hash1 = hashlib.sha256(password.encode()).hexdigest()
    hash2 = hashlib.sha256(password.encode()).hexdigest()
    print(f"Hash 1: {hash1}")
    print(f"Hash 2: {hash2}")
    print(f"Are they the same? {hash1 == hash2}")
    print("⚠️  PROBLEM: Same password = Same hash = Rainbow table attack!")
    
    # 2. WITH SALT 
    print("\n2. Hashing WITH Salt (Defeats Rainbow Tables):")
    print("-" * 60)
    salt1 = bcrypt.gensalt()
    salt2 = bcrypt.gensalt()
    hash1 = bcrypt.hashpw(password.encode(), salt1).decode()
    hash2 = bcrypt.hashpw(password.encode(), salt2).decode()
    print(f"Hash 1: {hash1}")
    print(f"Hash 2: {hash2}")
    print(f"Are they the same? {hash1 == hash2}")
    print("✓ BETTER: Different salts = Different hashes for same password!")
    
    # 3. WITH PEPPER - Extra layer of security
    print("\n3. Hashing WITH Salt AND Pepper (BEST):")
    print("-" * 60)
    peppered_password = password + pepper
    salt = bcrypt.gensalt()
    hash_with_pepper = bcrypt.hashpw(peppered_password.encode(), salt).decode()
    print(f"Original password: {password}")
    print(f"Secret pepper: {pepper}")
    print(f"Hash: {hash_with_pepper}")
    print("✓ BEST: Even if database is stolen, attacker needs the pepper!")



# SECTION 4: TWO-FACTOR AUTHENTICATION (2FA) WITH TOTP


class TOTPAuthenticator:
    """Class to handle TOTP-based 2FA"""
    
    def __init__(self, account_name="user@example.com", issuer_name="NSS Lab"):
        self.account_name = account_name
        self.issuer_name = issuer_name
        self.secret = pyotp.random_base32()
        self.totp = pyotp.TOTP(self.secret)
    
    def get_provisioning_uri(self):
        """Get the URI for QR code generation"""
        return self.totp.provisioning_uri(
            name=self.account_name,
            issuer_name=self.issuer_name
        )
    
    def generate_qr_code(self, filename="totp_qr.png"):
        """Generate and save QR code for authenticator app"""
        uri = self.get_provisioning_uri()
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(uri)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filename)
        return filename
    
    def get_current_code(self):
        """Get the current TOTP code"""
        return self.totp.now()
    
    def verify_code(self, code):
        """Verify a TOTP code"""
        return self.totp.verify(code)


def demo_totp():
    """Demonstrate TOTP 2FA"""
    print("\n" + "="*60)
    print("SECTION 4: TWO-FACTOR AUTHENTICATION (TOTP) DEMO")
    print("="*60)
    
    # Create authenticator
    auth = TOTPAuthenticator(account_name="student@nss.lab", issuer_name="NSS Workshop")
    
    print(f"\nSecret Key: {auth.secret}")
    print("(This would be stored securely in the database)")
    
    # Generate QR code
    qr_file = auth.generate_qr_code()
    print(f"\n✓ QR Code saved as: {qr_file}")
    print("  Scan this with Google Authenticator or Authy!")
    
    # Show current codes
    print("\nGenerating codes (they change every 30 seconds):")
    print("-" * 60)
    for i in range(3):
        code = auth.get_current_code()
        print(f"Current TOTP Code: {code}")
        print("  (Compare this with your authenticator app)")
        
        # Test verification
        is_valid = auth.verify_code(code)
        print(f"  Verification: {'✓ Valid' if is_valid else '✗ Invalid'}")
        
        if i < 2:
            print("\nWaiting 5 seconds...\n")
            time.sleep(5)
    
    # Test invalid code
    print("\nTesting invalid code:")
    print("-" * 60)
    fake_code = "000000"
    is_valid = auth.verify_code(fake_code)
    print(f"Code: {fake_code}")
    print(f"Verification: {'✓ Valid' if is_valid else '✗ Invalid (as expected)'}")



# SECTION 5: BRUTE FORCE ATTACK SIMULATION

def simulate_brute_force():
    """Simulate a dictionary-based brute force attack"""
    print("\n" + "="*60)
    print("SECTION 5: BRUTE FORCE ATTACK SIMULATION")
    print("="*60)
    
    # Common passwords to try
    common_passwords = [
        "password", "123456", "password123", "admin",
        "letmein", "welcome", "monkey", "1234567890",
        "abc123", "qwerty", "trustno1", "dragon"
    ]
    
    # Target password to crack
    target_password = "password"
    
    # Create hashes
    target_md5 = hash_with_md5(target_password)
    target_sha256 = hash_with_sha256(target_password)
    target_bcrypt = hash_with_bcrypt(target_password)
    
    print(f"\nTarget Password: '{target_password}' (shh, attacker doesn't know this)")
    print(f"Dictionary Size: {len(common_passwords)} passwords")
    
    # Attack MD5
    print("\n1. Attacking MD5 Hash:")
    print("-" * 60)
    print(f"Target Hash: {target_md5}")
    start_time = time.time()
    for i, pwd in enumerate(common_passwords, 1):
        hash_attempt = hash_with_md5(pwd)
        if hash_attempt == target_md5:
            elapsed = time.time() - start_time
            print(f"✗ CRACKED in {elapsed:.6f} seconds!")
            print(f"   Password found: '{pwd}' (after {i} attempts)")
            break
    
    # Attack SHA-256
    print("\n2. Attacking SHA-256 Hash:")
    print("-" * 60)
    print(f"Target Hash: {target_sha256}")
    start_time = time.time()
    for i, pwd in enumerate(common_passwords, 1):
        hash_attempt = hash_with_sha256(pwd)
        if hash_attempt == target_sha256:
            elapsed = time.time() - start_time
            print(f"✗ CRACKED in {elapsed:.6f} seconds!")
            print(f"   Password found: '{pwd}' (after {i} attempts)")
            break
    
    # "Attack" bcrypt
    print("\n3. Attacking bcrypt Hash:")
    print("-" * 60)
    print(f"Target Hash: {target_bcrypt}")
    print("Attempting to crack...")
    start_time = time.time()
    attempts = 0
    for i, pwd in enumerate(common_passwords[:5], 1):  # Only try first 5
        attempts += 1
        if verify_bcrypt(pwd, target_bcrypt):
            elapsed = time.time() - start_time
            print(f"✗ CRACKED in {elapsed:.4f} seconds!")
            print(f"   Password found: '{pwd}' (after {i} attempts)")
            break
    elapsed = time.time() - start_time
    print(f"\n⚠️  Notice: Just {attempts} attempts took {elapsed:.4f} seconds!")
    print("   With bcrypt, each attempt is slow. This is intentional!")
    print("   A full attack on bcrypt would take DAYS or YEARS, not seconds!")



# SECTION 6: COMPLETE AUTHENTICATION SYSTEM

class SecureAuthSystem:
    """A complete, secure authentication system"""
    
    def __init__(self):
        self.users = {}  # Mock database: {username: {password_hash, totp_secret}}
    
    def register_user(self, username, password):
        """Register a new user with password and 2FA"""
        print(f"\nRegistering user: {username}")
        print("-" * 60)
        
        # Step 1: Check password strength
        score, strength = PasswordChecker(password)
        if score < 4:
            print("\n✗ Registration failed: Password too weak!")
            print("  Please use a stronger password.")
            return False
        
        print("\n✓ Password strength acceptable")
        
        # Step 2: Hash the password
        password_hash = hash_with_bcrypt(password)
        print("✓ Password hashed securely with bcrypt")
        
        # Step 3: Set up 2FA
        totp_auth = TOTPAuthenticator(account_name=username, issuer_name="NSS Auth System")
        totp_secret = totp_auth.secret
        
        # Generate QR code
        qr_filename = f"{username}_totp_qr.png"
        totp_auth.generate_qr_code(qr_filename)
        print(f"✓ 2FA enabled - QR code saved as: {qr_filename}")
        
        # Step 4: Store in database
        self.users[username] = {
            'password_hash': password_hash,
            'totp_secret': totp_secret
        }
        
        print(f"\n✓ User '{username}' registered successfully!")
        print(f"  Scan {qr_filename} with your authenticator app")
        
        return True
    
    def authenticate(self, username, password, totp_code):
        """Authenticate a user with password and 2FA"""
        print(f"\nAuthenticating user: {username}")
        print("-" * 60)
        
        # Step 1: Check if user exists
        if username not in self.users:
            print("✗ Authentication failed: User not found")
            return False
        
        user_data = self.users[username]
        
        # Step 2: Verify password
        if not verify_bcrypt(password, user_data['password_hash']):
            print("✗ Authentication failed: Invalid password")
            return False
        
        print("✓ Password verified")
        
        # Step 3: Verify TOTP code
        totp = pyotp.TOTP(user_data['totp_secret'])
        if not totp.verify(totp_code):
            print("✗ Authentication failed: Invalid 2FA code")
            return False
        
        print("✓ 2FA code verified")
        
        print(f"\n✓ Authentication successful! Welcome, {username}!")
        return True
    
    def demo_system(self):
        """Demonstrate the complete authentication system"""
        print("\n" + "="*60)
        print("SECTION 6: COMPLETE AUTHENTICATION SYSTEM DEMO")
        print("="*60)
        
        # Register a user
        username = "alice"
        password = "MySecure2024Pass!"
        
        print("\n--- USER REGISTRATION ---")
        self.register_user(username, password)
        
        # Simulate authentication
        print("\n\n--- USER AUTHENTICATION ---")
        # Get current TOTP code
        totp = pyotp.TOTP(self.users[username]['totp_secret'])
        current_code = totp.now()
        
        print(f"\nSimulating login with correct credentials:")
        print(f"  Username: {username}")
        print(f"  Password: {password}")
        print(f"  2FA Code: {current_code}")
        
        self.authenticate(username, password, current_code)
        
        # Test failed authentication
        print("\n\nSimulating login with WRONG password:")
        self.authenticate(username, "WrongPassword123!", current_code)
        
        print("\n\nSimulating login with WRONG 2FA code:")
        self.authenticate(username, password, "000000")


# MAIN PROGRAM - RUN ALL DEMONSTRATIONS

def main():
    """Run all lab demonstrations"""
    print("="*60)
    print("NETWORKS AND SYSTEMS SECURITY - WEEK 3 LAB")
    print("Authentication and Access Control")
    print("="*60)
    
    # Section 1: Password Strength
    print("\n" + "="*60)
    print("SECTION 1: PASSWORD STRENGTH ANALYSIS")
    print("="*60)
    
    test_passwords = ["Pass123", "MyP@ssw0rd", "SecurePassword2024!"]
    for pwd in test_passwords:
        print(f"\n--- Testing password: {pwd} ---")
        PasswordChecker(pwd)
    
    # Section 2: Hashing
    demo_hashing()
    
    # Section 3: Salt and Pepper
    demo_salt_and_pepper()
    
    # Section 4: TOTP/2FA
    demo_totp()
    
    # Section 5: Brute Force
    simulate_brute_force()
    
    # Section 6: Complete System
    auth_system = SecureAuthSystem()
    auth_system.demo_system()


if __name__ == "__main__":
    main()
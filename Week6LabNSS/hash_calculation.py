# Hash Calculation - Lab Task 1
# Compute cryptographic hashes as IOCs for threat intelligence
import hashlib

def compute_hash(path, algorithm):
    h = hashlib.new(algorithm)
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

sample = "samples/Procmon.exe"

# Generate MD5, SHA1, and SHA256 hashes
print("MD5: ", compute_hash(sample, "md5"))
print("SHA1: ", compute_hash(sample, "sha1"))
print("SHA256:", compute_hash(sample, "sha256"))

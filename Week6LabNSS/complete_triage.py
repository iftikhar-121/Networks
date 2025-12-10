# Complete Static Triage Workflow - Lab Task 5
# Integrate all analysis techniques: hashing, strings, PE inspection, IOC extraction, YARA
import hashlib, pefile, re, yara

sample = "samples/Procmon.exe"

# Function to compute MD5, SHA1, SHA256 hashes
def compute_hashes(path):
    algos = ["md5", "sha1", "sha256"]
    output = {}
    for a in algos:
        h = hashlib.new(a)
        with open(path, "rb") as f:
            h.update(f.read())
        output[a] = h.hexdigest()
    return output

# Function to extract printable strings
def extract_strings(path):
    with open(path, "rb") as f:
        data = f.read()
    return re.findall(rb"[ -~]{4,}", data)

# Step 1: Display hashes
print("Hashes:", compute_hashes(sample))

# Step 2: Extract and display first 10 strings
print("\nStrings:")
print(extract_strings(sample)[:10])

# Step 3: Enumerate imported DLLs
print("\nImports:")
pe = pefile.PE(sample)
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    print(entry.dll.decode())

# Step 4: Extract IOCs (URLs and IP addresses)
print("\nIOCs:")
decoded = open(sample, "rb").read().decode(errors="ignore")
print("URLs:", re.findall(r"https?://[^\s\"']+", decoded))
print("IPs:", re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", decoded))

# Step 5: Apply YARA rule
print("\nYARA:")
rule = yara.compile(source="""
rule Simple {
    strings: $s = "http"
    condition: $s
}
""")
print(rule.match(sample))

# String Extraction - Lab Task 2
# Extract readable strings to identify IOCs (URLs, paths, registry keys)
import re

def extract_strings(path):
    with open(path, "rb") as f:
        data = f.read()
    pattern = rb"[ -~]{4,}"  # Match printable ASCII sequences (4+ chars)
    return re.findall(pattern, data)

sample = "samples/Procmon.exe"

strings = extract_strings(sample)
# Display first 20 strings
for s in strings[:20]:
    print(s.decode(errors="ignore"))

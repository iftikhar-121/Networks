# YARA Analysis - Lab Task 4
# Apply signature-based detection rules to identify file characteristics
import yara

sample = "samples/Procmon.exe"

# Define YARA rule to detect HTTP strings
rule_source = """
rule ContainsHTTP {
    strings:
        $s = "http"
    condition:
        $s
}
"""

rules = yara.compile(source=rule_source)
matches = rules.match(sample)
print(matches)

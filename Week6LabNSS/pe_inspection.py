# PE Header Inspection - Lab Task 3
# Analyze PE structure, entry point, and imported APIs
import pefile

sample = "samples/Procmon.exe"

pe = pefile.PE(sample)
# Display entry point (where execution begins) and image base
print("Entry Point:", hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))
print("Image Base:", hex(pe.OPTIONAL_HEADER.ImageBase))

# Show imported DLLs and their functions (first 5 per DLL)
print("\nImported DLLs and functions:")
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    print("  ", entry.dll.decode())
    for imp in entry.imports[:5]:
        print("   -", imp.name.decode() if imp.name else "None")

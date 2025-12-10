# Networks and System Security - Lab Assignments

> **Course:** Networks and System Security  
> **Student:** Iftikhar Hasan  


##  Repository Structure

This repository contains all practical lab assignments for the NSS course, covering various aspects of cybersecurity including cryptography, authentication, malware analysis, web security, and AI security.

```
.
├── Week2LabNSS/          # RSA Encryption & Key Exchange
├── Week3LabNSS/          # Authentication & Password Security
├── Week4LabNSS/          # File Integrity Monitoring
├── Week5LabNSS/          # Web Vulnerability Scanning
├── Week6LabNSS/          # Malware Analysis
├── Week7LabNSS/          # Network Reconnaissance
├── Week9LabNSS/          # AI Security Testing
└── SUBMISSION_REPORT.md  # Detailed submission report
```

##  Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager
- (Optional) nmap for Week 7
- (Optional) Ollama for Week 9

### Installation

**Option 1: Install all dependencies at once**
```bash
pip install cryptography bcrypt pyotp qrcode Pillow wapiti3 pefile yara-python requests python-nmap colorama ollama
```

**Option 2: Install per lab**
```bash
cd Week2LabNSS  # or any other week
pip install -r requirements.txt
```

## 📖 Lab Summaries

### Week 2: RSA Encryption & Key Exchange
Implements hybrid encryption using RSA and AES for secure message transmission over sockets.

**Key Features:**
- 2048-bit RSA key generation
- AES-256-CFB symmetric encryption
- Socket-based communication

```bash
cd Week2LabNSS
python generate_keys.py
python receiver.py  # Terminal 1
python sender.py    # Terminal 2
```

---

### Week 3: Authentication & Password Security
Comprehensive authentication system demonstrating password strength analysis, hashing algorithms, and two-factor authentication.

**Key Features:**
- Password strength scoring system
- Multiple hashing methods (MD5, SHA-256, bcrypt)
- TOTP-based 2FA with QR codes
- Brute force attack simulation

```bash
cd Week3LabNSS
python Password.py
```

---

### Week 4: File Integrity Monitoring
Tools for generating cryptographic hashes, scanning for malicious signatures, and detecting file modifications.

**Key Features:**
- SHA-256 hash generation
- Signature-based scanning
- Baseline comparison for change detection

```bash
cd Week4LabNSS
python Hashing.py sample_files hashes.csv
python SignatureScan.py sample_files
python CompareBaseline.py baseline.csv current.csv
```

---

### Week 5: Web Vulnerability Scanning
Wapiti scanner wrapper for automated web application security testing on approved training targets.

**Key Features:**
- Automated vulnerability scanning
- HTML report generation
- Configurable scan parameters

```bash
cd Week5LabNSS
python lab_wapiti.py --gruyere-id YOUR_ID
# or
python lab_wapiti.py --juice-shop
```

---

### Week 6: Malware Analysis
Static analysis toolkit for examining suspicious executables without execution.

**Key Features:**
- Cryptographic hash calculation
- String extraction
- PE header analysis
- YARA rule matching

```bash
cd Week6LabNSS
python complete_triage.py
```

---

### Week 7: Network Reconnaissance
Network scanning and information gathering tools for authorized security assessments.

**Key Features:**
- TCP port scanning
- Service version detection (via nmap)
- WHOIS information lookup
- HTTP header reconnaissance

```bash
cd Week7LabNSS
python port_scanner.py
python nmap_scanner.py
python whois_lookup.py
python black_box_recon.py
```

---

### Week 9: AI Security Testing
Comprehensive testing framework for evaluating security vulnerabilities in Large Language Models.

**Key Features:**
- Prompt injection testing
- Data poisoning experiments
- Model inversion attacks
- Model extraction techniques
- Multi-model comparison
- Defense strategy implementation

```bash
cd Week9LabNSS
# Ensure Ollama is running: ollama serve
# Pull models: ollama pull smollm2:1.7b
# For Part III, also pull: ollama pull llama3.2:3b phi3:mini tinyllama
python part1_deploy_model.py
python part2a_prompt_injection.py
python part2b_data_poisoning.py
python part2c_model_inversion.py
python part2d_model_extraction.py
python part3_multi_model_testing.py
python part4_defense_strategies.py
```

---

## Testing Status

All labs have been tested and verified for functionality:

| Week | Lab Name | Status | Test Date |
|------|----------|--------|-----------|
| 2 | RSA Encryption | ✅ Passing | 2025-12-10 |
| 3 | Authentication | ✅ Passing | 2025-12-10 |
| 4 | File Integrity | ✅ Passing | 2025-12-10 |
| 5 | Web Scanning | ✅ Passing | 2025-12-10 |
| 6 | Malware Analysis | ✅ Passing | 2025-12-10 |
| 7 | Network Recon | ✅ Passing | 2025-12-10 |
| 9 | AI Security | ✅ Passing | 2025-12-10 |

## 📋 Requirements

### Python Packages
Each lab has its own `requirements.txt` file. Key dependencies include:

- **Week 2:** cryptography
- **Week 3:** bcrypt, pyotp, qrcode, Pillow
- **Week 4:** (No external dependencies)
- **Week 5:** wapiti3
- **Week 6:** pefile, yara-python
- **Week 7:** requests, python-nmap, colorama
- **Week 9:** ollama

### System Requirements
- **Week 7:** nmap must be installed on the system
- **Week 9:** Ollama service must be running locally

##  Security Notice

These tools are created for educational purposes as part of a cybersecurity course. Some tools perform security testing and reconnaissance activities.

**Important:**
- Only use these tools on systems you own or have explicit permission to test
- Unauthorized use of these tools may be illegal
- Always follow responsible disclosure practices
- Respect privacy and legal boundaries

##  Academic Integrity

This repository contains original work completed as part of course assignments. 

##  License

This project is created for educational purposes as part of a university course.

Generative AI was used to research structure and help with the understanding of the lab work
---

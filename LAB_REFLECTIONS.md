# NSS Lab Reflections

**Student:** Mohammad Iftikhar Hasan  
**Course:** Networks and System Security  

---

## Week 2: RSA Encryption & Key Exchange
This lab was my first real dive into **hybrid encryption**, and it clarified exactly *why* we don't just use RSA for everything. I realized that RSA is computationally expensive and has strict size limits (roughly 245 bytes for 2048-bit keys), making it impractical for large files.

To solve this, I implemented the standard industry approach: encrypting the message with **AES-256-CFB** (for speed) and then locking that AES key with **RSA-2048**.

**The Hurdles:**
The biggest headache I faced was **socket timing**. Initially, my sender would try to push data before the receiver was fully listening, which taught me a hard lesson about managing socket lifecycles. I also had to rely on `pickle` for serialization. While it worked for this demo, I recognize that in a production environment, I’d need to use JSON or Protocol Buffers to avoid the security risks associated with unpickling untrusted data.

---

## Week 3: Authentication & Password Security
This week was a paradigm shift in how I view passwords. I learned that "fast" code is actually an enemy here; algorithms like MD5 are useless for passwords because GPUs can crunch billions of them per second. I implemented **bcrypt**, utilizing a work factor (cost parameter) to deliberately slow down the hashing process to ~0.3 seconds, making brute-force attacks impractical.

**Key Implementation Details:**
* **Entropy:** I learned to calculate password strength mathematically (bits of entropy) rather than just guessing.
* **Salting & Peppering:** I implemented salts to defeat rainbow tables and "peppers" (secret values stored separately from the DB) to add a layer of defense against SQL dumps.
* **2FA:** Implementing **TOTP** (like Google Authenticator) was rewarding, though I struggled initially with time-drift issues. I learned that production servers need a tolerance window (usually ±30 seconds) to account for slight clock desynchronizations.

---

## Week 4: File Integrity Monitoring (FIM)
Building a FIM tool felt like building a digital burglar alarm. The core concept was establishing a **baseline** of known-good SHA-256 hashes and then monitoring for deviations. I also added a signature scanner to look for suspicious Python calls like `eval` or `socket.connect`.

**The "False Positive" Trap:**
The biggest challenge was context. My scanner immediately flagged standard system files because they contained "suspicious" strings like `import os`. It taught me that **signature scanning is noisy**. In the real world, I can see why tools like Tripwire are essential for compliance (PCI-DSS), but they require significant tuning to balance security with usability. If I were to improve this, I'd move from periodic scanning to real-time monitoring using `inotify`.

---

## Week 5: Web Vulnerability Scanning
I used **Wapiti** to perform black-box testing on vulnerable targets (Gruyere and Juice Shop). It was fascinating to see how an automated tool probes for **SQL Injection** and **XSS** by fuzzing inputs with payloads like `' OR '1'='1`.

**Reflection on Automation:**
While the tool is powerful, I quickly noticed its limitations. It’s great for finding low-hanging fruit, but it lacks the context to understand business logic vulnerabilities or complex authentication bypasses. It also generates a fair amount of false positives. This lab reinforced that automated scanners are just the *start* of the security process, not the *end*—they support manual penetration testing, they don't replace it.

---

## Week 6: Malware Analysis (Static)
This week felt like digital forensics. Instead of running the malware (dynamic analysis), I learned how to dissect binaries statically to find **Indicators of Compromise (IOCs)** without infecting my machine.

**What I Did:**
I used tools to extract strings, analyze **PE headers**, and write **YARA rules** to identify malicious patterns.

**The Reality Check:**
I realized how easily attackers can defeat basic static analysis. Simple obfuscation or packing (compressing the executable) can hide all the strings I was looking for. While extracting URLs and IP addresses is useful for threat intelligence, static analysis has to be paired with dynamic sandboxing to be truly effective against modern, evasive malware.

---

## Week 7: Network Reconnaissance
Reconnaissance is the art of "looking without touching"—or at least, touching very lightly. I explored **Nmap** for port scanning and service fingerprinting (`-sV`) to map out attack surfaces.

**Ethical & Technical Constraints:**
I gained a healthy respect for the legal and ethical boundaries of scanning; unauthorized scanning is indistinguishable from an attack. Technically, the challenge was balancing speed vs. stealth. Aggressive scans are fast but trigger every IDS/IPS on the network. I learned that a good pentester spends more time researching (WHOIS, passive recon) than they do launching loud scans.

---

## Week 9: AI Security Testing
This was the most unique lab, as securing LLMs is the "Wild West" of cybersecurity. Unlike traditional code where we sanitize specific characters, **Prompt Injection** attacks use natural language to trick the model (e.g., "Ignore previous instructions").

**Model Selection Strategy:**
For Parts I and II (deployment and individual attack testing), I used **SmollM2 1.7B** as the primary model - this provided a consistent baseline for security testing. For Part III (multi-model comparison), I tested three different models with varying characteristics:
- **Llama 3.2 3B** - Larger model with stronger safety alignment
- **Phi-3 Mini** - Microsoft's architecture with different training approach
- **TinyLlama** - Smallest model (1.1B) for lightweight comparison

This approach allowed me to observe how model size and architecture affect vulnerability patterns.

**The Experience:**
Setting up **Ollama** locally was a technical hurdle involving model quantization and resource management. Once running, I attempted various attacks including data poisoning and model extraction. The scariest realization was the **alignment problem**: it is incredibly difficult to mathematically prove that an AI model will not do something malicious when the input interface is open-ended human language. Traditional firewalls don't work here; we need new semantic defenses.

**Key Observations:**
- **Prompt Injection (SmollM2):** Smaller models are more susceptible to instruction override
- **Data Poisoning:** Session-based manipulation shows varying persistence
- **Model Inversion:** Privacy risks from potential training data exposure
- **Model Extraction:** Consistent outputs make behavioral cloning possible
- **Multi-Model Analysis (Part III):** Discovered that larger models (Llama 3.2) show better resistance to simple attacks, while smaller models (TinyLlama) are faster but more vulnerable. Phi-3 showed interesting middle-ground behavior, suggesting architecture matters as much as size.

---

## Overall Course Reflection

**The Big Picture:**
If I had to summarize this course in one sentence: **Security is a series of trade-offs.**

Whether it was choosing bcrypt (security) over fast hashing (performance), or configuring Nmap for stealth (security) vs. speed (efficiency), there is never a "perfect" solution—only managed risk.

**Growth:**
I’ve moved from just knowing definitions to understanding implementations. I can now write a YARA rule, calculate password entropy, and implement a secure handshake. Moving forward, I want to dive deeper into **dynamic malware analysis** and **AI Red Teaming**, as I feel these are the areas where the industry is heading next.
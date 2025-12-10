import os
import re
import sys

SIGNATURES = [
    r"eval\(",
    r"base64\.b64decode",
    r"socket\.connect",
    r"exec\(",
    r"import\s+os",
]

patterns = [re.compile(s) for s in SIGNATURES]


def scan_file(path: str):
    findings = []
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            for i, line in enumerate(f, start=1):
                for p in patterns:
                    if p.search(line):
                        findings.append((i, p.pattern))
    except Exception as e:
        findings.append((0, f"read_error: {e}"))
    return findings


def iter_files(root: str):
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            yield os.path.join(dirpath, name)


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else '.'
    suspicious = {}
    for path in iter_files(target):
        hits = scan_file(path)
        if hits:
            suspicious[path] = hits

    if not suspicious:
        print('No signatures found.')
        return

    for path, hits in suspicious.items():
        print(f"[SUSPICIOUS] {path}")
        for line_no, pat in hits:
            print(f"  line {line_no}: matched {pat}")

if __name__ == '__main__':
    main()

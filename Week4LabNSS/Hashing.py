# importing sys for getting commandline arguments
import sys

# importing hashlib for getting sha256() hash function
import hashlib

import os 
import csv
from datetime import datetime, timezone

BUF_SIZE = 1024 * 1024


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(BUF_SIZE), b''):
            h.update(chunk)
    return h.hexdigest()


def iter_files(root: str):
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            yield os.path.join(dirpath, name)


def write_hashes(input_dir: str, out_csv: str):
    ts = datetime.now(timezone.utc).astimezone().isoformat()
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['file_name', 'sha256', 'timestamp'])
        for path in sorted(iter_files(input_dir)):
            rel = os.path.relpath(path, start=input_dir)
            w.writerow([rel, sha256_file(path), ts])


def main():
    input_dir = sys.argv[1] if len(sys.argv) > 1 else 'sample_files'
    out_csv = sys.argv[2] if len(sys.argv) > 2 else 'hashes.csv'
    if not os.path.isdir(input_dir):
        print(f"Input directory not found: {input_dir}")
        sys.exit(2)
    write_hashes(input_dir, out_csv)
    print(f"Wrote hashes for files under '{input_dir}' to '{out_csv}'")


if __name__ == '__main__':
    main()
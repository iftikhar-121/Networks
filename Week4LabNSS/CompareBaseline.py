
import csv
import os
import sys

# Compare current hashes (generated CSV) against baseline CSV
# Reports: modified, deleted, and new files

def load_hashes(csv_path: str) -> dict:
    hashes = {}
    with open(csv_path, newline='', encoding='utf-8') as f:
        r = csv.DictReader(f)
        for row in r:
            hashes[row['file_name']] = row['sha256']
    return hashes

def compare(baseline_csv: str, current_csv: str):
    base = load_hashes(baseline_csv)
    curr = load_hashes(current_csv)

    modified = []
    deleted = []
    added = []

    for name, h in base.items():
        if name not in curr:
            deleted.append(name)
        elif curr[name] != h:
            modified.append(name)

    for name in curr.keys():
        if name not in base:
            added.append(name)

    return modified, deleted, added

def main():
    if len(sys.argv) < 3:
        print(f"Usage: {os.path.basename(sys.argv[0])} <baseline.csv> <current.csv>")
        sys.exit(2)

    baseline_csv = sys.argv[1]
    current_csv = sys.argv[2]

    m, d, a = compare(baseline_csv, current_csv)

    print('Modified:', *m or ['None'])
    print('Deleted:', *d or ['None'])
    print('Added:', *a or ['None'])

if __name__ == '__main__':
    main()

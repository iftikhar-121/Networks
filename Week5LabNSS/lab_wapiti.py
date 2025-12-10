#!/usr/bin/env python3
"""
Week 05 Web Security Lab - Wapiti Scanner
Scans approved training targets and generates HTML reports.
"""

import argparse
import os
import shutil
import subprocess
import sys
from datetime import datetime

APPROVED_TARGETS = {
    "gruyere": "https://google-gruyere.appspot.com/{instance_id}/",
    "juice": "https://juice-shop.herokuapp.com/",
}

DEFAULT_MODULES = "all"
DEFAULT_DEPTH = 2
REPORT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "reports"))


def ensure_wapiti_available() -> str:
    """Check if wapiti is available, return executable path."""
    exe = shutil.which("wapiti")
    if exe:
        return exe
    try:
        subprocess.run([sys.executable, "-m", "wapiti", "--version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return f"{sys.executable} -m wapiti"
    except Exception:
        print("Wapiti is not available. Install with: pip install wapiti3", file=sys.stderr)
        raise SystemExit(1)


def build_command(wapiti_cmd: str, url: str, out_path: str, modules: str, max_depth: int, timeout: int, headers: list[str], cookies: list[str]) -> list[str]:
    """Build Wapiti command with parameters."""
    cmd = []
    if " -m wapiti" in wapiti_cmd:
        cmd = [sys.executable, "-m", "wapiti"]
    else:
        cmd = [wapiti_cmd]
    
    if isinstance(cmd[0], str) and os.path.sep in cmd[0] and len(cmd) == 1:
        cmd = [cmd[0]]

    cmd += ["-u", url, "-m", modules, "-d", str(max_depth), "-f", "html", "-o", out_path, "-t", str(timeout)]

    for h in headers:
        cmd += ["-H", h]
    for c in cookies:
        cmd += ["-C", c]

    return cmd


def run_scan(name: str, url: str, modules: str, max_depth: int, timeout: int, headers: list[str], cookies: list[str]) -> str:
    """Execute Wapiti scan and save HTML report."""
    os.makedirs(REPORT_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_file = os.path.join(REPORT_DIR, f"{name}_wapiti_report_{timestamp}.html")

    wapiti = ensure_wapiti_available()
    cmd = build_command(wapiti, url, out_file, modules, max_depth, timeout, headers, cookies)

    print(f"Running Wapiti against {url}\nReport will be saved to: {out_file}")
    try:
        proc = subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        print(proc.stdout)
    except subprocess.CalledProcessError as e:
        print("Scan failed:", e.stdout or "")
        raise SystemExit(e.returncode)

    if not os.path.exists(out_file):
        print("Expected report not found:", out_file)
        raise SystemExit(2)

    print("Scan complete. HTML report:", out_file)
    return out_file


def parse_args():
    p = argparse.ArgumentParser(description="Run Wapiti scans for NSS Week 05 Lab")
    grp = p.add_mutually_exclusive_group(required=True)
    grp.add_argument("--gruyere-id", help="Your Google Gruyere instance ID (digits)")
    grp.add_argument("--juice-shop", action="store_true", help="Scan OWASP Juice Shop")

    p.add_argument("--modules", default=DEFAULT_MODULES, help="Wapiti modules set (e.g., classic, blindsql, all)")
    p.add_argument("--max-depth", type=int, default=DEFAULT_DEPTH, help="Crawler max depth")
    p.add_argument("--timeout", type=int, default=15, help="Request timeout seconds")
    p.add_argument("--header", action="append", default=[], help="Extra header, can be used multiple times")
    p.add_argument("--cookie", action="append", default=[], help="Cookie string, can be used multiple times")

    return p.parse_args()


def main():
    """Main entry point."""
    args = parse_args()

    if args.gruyere_id:
        url = APPROVED_TARGETS["gruyere"].format(instance_id=args.gruyere_id.strip())
        name = "gruyere"
    else:
        url = APPROVED_TARGETS["juice"]
        name = "juice_shop"

    report = run_scan(name, url, args.modules, args.max_depth, args.timeout, args.header, args.cookie)
    print("\nOpen the report in your browser:", report)


if __name__ == "__main__":
    main()

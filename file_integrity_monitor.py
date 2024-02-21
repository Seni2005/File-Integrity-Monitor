#!/usr/bin/env python3
import hashlib
import json
import os
from pathlib import Path

HASH_FILE = "hashes.json"

def hash_file(filepath):
    """Return SHA256 hash of a file."""
    h = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()

def load_hashes():
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, "r") as f:
            return json.load(f)
    return {}

def save_hashes(hashes):
    with open(HASH_FILE, "w") as f:
        json.dump(hashes, f, indent=4)

def initialize(directory):
    """Store baseline hashes for all files in directory."""
    hashes = {}
    for file in Path(directory).rglob("*"):
        if file.is_file():
            hashes[str(file)] = hash_file(file)
    save_hashes(hashes)
    print(f"[+] Baseline created for {len(hashes)} files.")

def verify(directory):
    """Check current hashes against baseline."""
    old_hashes = load_hashes()
    if not old_hashes:
        print("[-] No baseline found. Run initialize first.")
        return

    changes_found = False

    for file in Path(directory).rglob("*"):
        if file.is_file():
            h = hash_file(file)
            path = str(file)
            if path not in old_hashes:
                print(f"[NEW] {path}")
                changes_found = True
            elif old_hashes[path] != h:
                print(f"[MODIFIED] {path}")
                changes_found = True

    for path in old_hashes:
        if not Path(path).exists():
            print(f"[DELETED] {path}")
            changes_found = True

    if not changes_found:
        print("[OK] No changes detected.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Simple File Integrity Checker")
    parser.add_argument("action", choices=["init", "verify"], help="Action to perform")
    parser.add_argument("directory", help="Directory to monitor")
    args = parser.parse_args()

    if args.action == "init":
        initialize(args.directory)
    elif args.action == "verify":
        verify(args.directory)

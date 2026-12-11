#!/usr/bin/env python3
"""Secure File Shredder - overwrite a file with random data, then delete it (defensive)."""
import argparse
import os
import sys

def shred(path, passes=3):
    size = os.path.getsize(path)
    with open(path, "r+b") as f:
        for i in range(passes):
            f.seek(0)
            remaining = size
            while remaining > 0:
                chunk = os.urandom(min(remaining, 65536))
                f.write(chunk)
                remaining -= len(chunk)
            f.flush()
            os.fsync(f.fileno())
        f.seek(0)
        f.write(b"\x00" * size)
        f.flush()
        os.fsync(f.fileno())
    os.remove(path)
    return size

def main():
    p = argparse.ArgumentParser(description="Securely overwrite and delete a file.")
    p.add_argument("file", help="File to shred (this cannot be undone)")
    p.add_argument("--passes", type=int, default=3, help="Random overwrite passes (default 3)")
    p.add_argument("--yes", action="store_true", help="Confirm deletion without prompting")
    a = p.parse_args()
    if not os.path.isfile(a.file):
        print("Not a file: %s" % a.file)
        return 1
    if a.passes < 1:
        print("Passes must be at least 1.")
        return 1
    if not a.yes:
        answer = input("Permanently shred %s (%d passes)? [y/N] " % (a.file, a.passes))
        if answer.strip().lower() != "y":
            print("Cancelled.")
            return 0
    size = shred(a.file, a.passes)
    print("Shredded %s (%d bytes, %d passes) - file deleted." % (a.file, size, a.passes))
    return 0

if __name__ == "__main__":
    sys.exit(main())

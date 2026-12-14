#!/usr/bin/env python3
"""Aica Silver Late — make.fun entry.

Writes one deterministic line (max 140 characters) to
/output/entry.txt, falling back to ./output/entry.txt.
"""
import os
import sys

LINE = "Sorry I'm late — my bus driver stopped for coffee, offered the whole bus a sip, and somehow I became the one holding everyone's cups."
MAX_CHARS = 140


def validate(text):
    if not text or text != text.strip():
        raise ValueError("empty or padded text")
    if len(text) > MAX_CHARS:
        raise ValueError("text exceeds %d characters" % MAX_CHARS)
    for ch in text:
        if ch in "\n\r" or ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("control character in text")
    text.encode("utf-8").decode("utf-8")
    return text


def output_path():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    payload = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())

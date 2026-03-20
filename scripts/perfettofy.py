#
# Copyright (c) 2026 Andre Leppik
# SPDX-License-Identifier: MIT
#

import struct
import subprocess
import json
import sys

# Configuration
ADDR2LINE_PATH = "arm-none-eabi-addr2line"
ELF_FILE = "../out/build/Debug/src/blink_rtos.elf"
INPUT_BINARY = "rtt.bin"
OUTPUT_JSON = "trace.json"

def resolve_address(addr, cache):
    if addr in cache:
        return cache[addr]
    
    try:
        # Resolve hex address to function name
        result = subprocess.check_output(
            [ADDR2LINE_PATH, "-f", "-e", ELF_FILE, hex(addr)]
        ).decode('utf-8').splitlines()
        func_name = result[0] if result[0] != "??" else f"0x{addr:08X}"
    except Exception:
        func_name = f"0x{addr:08X}"
    
    cache[addr] = func_name
    return func_name

def convert():
    symbol_cache = {}
    trace_events = []
    
    # FORMAT: 
    # B = 1 byte (Tag)
    # I = 4 bytes (Timestamp)   
    # I = 4 bytes (this_fn)
    # I = 4 bytes (call_site)
    # Total = 13 bytes
    packet_format = "<BIII" 
    packet_size = struct.calcsize(packet_format)

    try:
        with open(INPUT_BINARY, "rb") as f:
            while True:
                data = f.read(packet_size)
                if len(data) < packet_size:
                    break
                
                tag, ts, fn_addr, caller_addr = struct.unpack(packet_format, data)
                
                # Logic: tag 1 = Begin, tag 2 = End
                phase = "B" if tag == 0x01 else "E"
                name = resolve_address(fn_addr, symbol_cache)
                
                trace_events.append({
                    "name": name,
                    "cat": "function",
                    "ph": phase,
                    "ts": ts,
                    "pid": 1,
                    "tid": 1,
                    "args": {"caller": hex(caller_addr)} if phase == "B" else {}
                })
                
        with open(OUTPUT_JSON, "w") as f:
            json.dump(trace_events, f, indent=2)
            
        print(f"Successfully processed {len(trace_events)} events into {OUTPUT_JSON}")
        
    except FileNotFoundError:
        print(f"Error: Could not find {INPUT_BINARY}")

if __name__ == "__main__":
    convert()
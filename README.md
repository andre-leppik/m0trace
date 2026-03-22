# **m0trace**

![alt text](assets/perfetto-view.png)

A minimal example of using GCC function instrumentation and SEGGER RTT to profile an RP2040 (Cortex-M0+) project.

## How it Works

1. GCC with instrumented functions enabled will add calls to `__cyg_profile_func_enter` and `__cyg_profile_func_exit` on every function start and exit.
2. These function will send a 13-byte binary packet over the RTT channel consisting of a tag, timestamp, this_fn and call_site.
3. A Python script converts the binary data into a JSON trace for [Perfetto](https://ui.perfetto.dev/).

## Quick Start (Linux)

### 1. Capture Data

Build and run the firmware. The example project auto setups RTT and the TCP/IP server, use `nc` (netcat) to save the raw stream to file:

```bash
nc localhost 9090 > trace.bin
```

> [!NOTE]  
> In the `.gdbinit` file, the RTT setup could require an extra param `eval "monitor rtt setup 0x%x 0x100 SEGGER", $rtt_addr`

### 2. Convert

Turn the binary blob into a Perfetto-readable trace file. The `perfettofy.py` script uses `arm-none-eabi-addr2line` to resolve function names from your ELF file. Adjust the configuration constants according to your setup.

```bash
python3 perfettofy.py
```

### 3. View

Open [ui.perfetto.dev](https://ui.perfetto.dev/) and drag and drop `trace.json` into the browser.

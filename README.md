# **m0trace**

![alt text](assets/perfetto-view.png)

This a simple demo project to illustrate gcc's instrumentation function profiling for the Cortex M0 and M0+ controllers. The example is built with Pi Pico (RP2040).

## Quick Start

1. Start the debug session
2. Setup RTT (have a look at .gdbinit)
3. Start the program
4. Collect the binary data via
    ```shell
    nc localhost 9090 > trace.bin
    ```
5. Stop trace collection and convert raw bytes to Perfetto json log
    ```shell
    python3 scripts/perfettofy.py
    ```
6. Go to https://ui.perfetto.dev/ and upload the log to view

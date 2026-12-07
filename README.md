![NetworkToolkit project cover](assets/project-cover.svg)

# NetworkToolkit (Network Diagnostic Tool)

A CLI-based network diagnostic and socket programming learning project developed in Python for the **Network Programming** course. It bundles eight small networking utilities—machine inspection, interface discovery, TCP echo testing, IPv4 conversion, SNTP time comparison, a simple chat tool, socket configuration checks, and log-based error viewing—into a single menu-driven script.

---

## Purpose

This project was created to practice core networking concepts in Python, including TCP/UDP socket communication, binary data packing/unpacking, SNTP time queries, and basic diagnostic logging.

---

## Modules

1. **Local Machine Info (`local_machine_info`)**
   - Retrieves and logs the local machine's hostname and IPv4 address using `socket.gethostname()` and `socket.gethostbyname()`.
2. **Network Interfaces (`get_network_interfaces`)**
   - Enumerates local network interfaces and logs their IPv4, IPv6, and MAC addresses using `psutil.net_if_addrs()`.
3. **Echo Test (`run_echo_test_subprocess` / `echo_test_Server` / `echo_Client`)**
   - Launches a TCP echo server on `localhost:12345` in a new Windows Command Prompt (`main.py --server`), waits 5 seconds, connects as a client, sends `"Test Message"`, and verifies that the echoed response matches.
4. **IP Address Converter (`ipv4_Converter`)**
   - Accepts an IPv4 address from user input, converts it to packed 32-bit binary (`socket.inet_aton`) and hexadecimal format, and unpacks it back (`socket.inet_ntoa`).
5. **SNTP Time Sync (`sntp_time_sync`)**
   - Queries `pool.ntp.org` over UDP port `123` using SNTP, compares the returned timestamp with local system time, and reports the time difference.
6. **Simple Chat Module (`run_simple_chat`)**
   - Provides a turn-based TCP chat on `localhost:12346` between a server (`s`) and a client (`c`) started in separate terminals. Messages are saved to `chat_<random_id>.txt`.
7. **Socket Settings (`socket_settings`)**
   - Displays the configured `TIMEOUT` (`10` seconds) and `BUFFER_SIZE` (`2048` bytes), and tests `setblocking(False)` / `settimeout(TIMEOUT)` on a temporary socket.
8. **Error Management (`error_management`)**
   - Reads `network_diagnostic_log.txt` and displays up to the last 5 log lines containing `"Error"`.

---

## Installation

### Requirements
- Python 3.6+
- `psutil`

### Setup

```bash
pip install -r requirements.txt
```

---

## Usage

Run the interactive menu from the project directory:

```bash
python main.py
```

Select an option from `1` to `9`:

- **Option 3 (Echo Test):** Automatically spawns a separate server window (`--server`) and runs the client test. Close the server terminal manually after the test completes.
- **Option 6 (Simple Chat Module):** Open two terminals, run `python main.py` in both, choose `6`, then enter `s` in one terminal (server) and `c` in the other (client). Type `exit` or press Enter on an empty line to end the chat.

### Generated Files
- `network_diagnostic_log.txt` — General diagnostic logs with timestamps.
- `chat_<random_id>.txt` — Saved transcripts from Simple Chat sessions.

---

## Platform Dependencies & Limitations

- **Windows Dependency (Module 3):** `run_echo_test_subprocess()` uses Windows-specific `start "" cmd /k` via `subprocess.Popen(..., shell=True)`, so Option 3 is intended for Windows. Other modules use cross-platform Python standard library and `psutil` APIs.
- **Turn-Based Chat (Module 6):** `simple_chat_server()` and `simple_chat_client()` use synchronous, blocking `input()` and `recv()` calls, meaning participants must alternate turns strictly.
- **Socket Timeout:** Both `TIMEOUT = 10` seconds and `BUFFER_SIZE = 2048` bytes are fixed constants; idle connections or slow responses exceeding 10 seconds will time out.
- **SNTP Fallback & Latency:** `get_sntp_time()` queries `pool.ntp.org:123` on each `log_message()` call and falls back to local `time.time()` if the NTP server is unreachable.
- **Socket Settings Check (Module 7):** `socket_settings()` tests `setblocking(False)` followed immediately by `settimeout(TIMEOUT)` on a temporary socket (which resets the socket to a 10-second timeout) and does not alter global runtime settings.

---

## Project Info

- **Author:** Furkan Yılmaz
- **University:** Adana Alparslan Türkeş Science and Technology University (Computer Science)
- **Course:** Network Programming
- **Date:** March 2025 (`19/03/2025`)
- **License:** For educational purposes only

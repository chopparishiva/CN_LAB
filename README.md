# 🌐 Computer Networks Lab Using Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![TCP](https://img.shields.io/badge/Protocol-TCP-2563EB)
![UDP](https://img.shields.io/badge/Protocol-UDP-0891B2)
![DNS](https://img.shields.io/badge/Networking-DNS-7C3AED)
![File Transfer](https://img.shields.io/badge/TCP-File%20Transfer-16A34A)
![VS Code](https://img.shields.io/badge/Editor-VS%20Code-007ACC)

**Practical exploration of computer networking through Python socket programming.**

## 📌 Project Overview

This repository brings together three networking laboratory experiments: a DNS client-server simulation, UDP message exchange, and TCP-based file transfer. Each experiment has its own Python client and server, accompanied by execution screenshots. The development environment is Visual Studio Code on macOS.

The DNS simulation uses a custom TCP request-response application and the system resolver; it is not an implementation of the standard DNS wire protocol.

## 🎯 Objectives

- Implement client-server communication using Python sockets.
- Compare connection-oriented and connectionless transport protocols.
- Resolve domain names to IP addresses using the system resolver.
- Transfer binary files over a TCP connection using a custom message format.
- Understand IP addresses, ports, socket types, buffering and acknowledgments.
- Document practical networking experiments and their execution.

## 🧪 Lab Experiments

| No. | Experiment | Transport | Port | Evidence |
|:---:|---|:---:|:---:|---|
| 01 | DNS Client-Server Simulation | TCP | 5000 | Execution screenshots |
| 02 | UDP Client-Server Communication | UDP | 5001 | Execution screenshots |
| 03 | TCP File Transfer | TCP | 5001 | Execution screenshots |

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| `socket` | TCP and UDP network communication |
| `os` | File validation, metadata and directory management |
| `struct` | Binary encoding and decoding of file metadata |
| TCP | Reliable, ordered byte-stream transport |
| UDP | Connectionless datagram transport |
| DNS | Domain name resolution |
| Visual Studio Code | Code editing and terminal execution |
| macOS | Development environment |
| GitHub | Source code and documentation hosting |

All imported modules are part of the Python standard library; no third-party packages are required.

## 📂 Repository Structure

```text
Computer-Networks-Lab-Python/
├── client.py                 # DNS client
├── server.py                 # DNS server
├── udp_client.py             # UDP client
├── udp_server.py             # UDP server
├── tcp_client.py             # TCP file transfer client
├── tcp_server.py             # TCP file transfer server
├── CLIENT-OUTPUT.png         # DNS client screenshot
├── SERVER-OUTPUT.png         # DNS server screenshot
├── UDP_CLIENT.png            # UDP client screenshot
├── UDP_SERVER.png            # UDP server screenshot
├── TCP_CLIENT_OUTPUT.png     # TCP client screenshot
├── TCP_SERVER_OUTPUT.png     # TCP server screenshot
└── README.md                 # Repository documentation
```

The TCP server creates a `received_files/` directory at runtime to store incoming files.

## 🏗️ System Architecture

### Experiment 01 — DNS Client-Server Simulation

```text
                         TCP : 5000
+---------------+  Domain name   +---------------+
|  DNS Client   | -------------> |  DNS Server   |
|   client.py   | <------------- |   server.py   |
+---------------+  IP addresses  +-------+-------+
                                         |
                                         v
                                 System DNS resolver
```

The client sends a domain name to the server. The server uses system name resolution to obtain IP addresses and returns them to the client.

### Experiment 02 — UDP Client-Server Communication

```text
                         UDP : 5001
+---------------+  Text message  +---------------+
|  UDP Client   | -------------> |  UDP Server   |
| udp_client.py | <------------- | udp_server.py |
+---------------+ Acknowledgment +---------------+
```

The client sends text datagrams without creating a TCP-style connection. The server displays each message and replies with an application-level acknowledgment. Entering `exit` terminates the exchange and stops the server.

### Experiment 03 — TCP File Transfer

```text
                          TCP : 5001
+---------------+   File metadata   +---------------+
|  TCP Client   | ----------------> |  TCP Server   |
| tcp_client.py |   File contents   | tcp_server.py |
|               | ----------------> |               |
|               | <---------------- |               |
+---------------+    Confirmation   +-------+-------+
                                            |
                                            v
                                     received_files/
```

The client accepts a file path and checks that it points to an existing file. It connects to the server, sends the filename and file size, and streams the file contents in blocks of up to 4096 bytes. The server reads the declared number of bytes, saves the file locally and sends a confirmation message after receiving it.

#### File Transfer Protocol

| Order | Field | Size / Format |
|:---:|---|---|
| 1 | Filename length | 2-byte unsigned integer, big-endian (`!H`) |
| 2 | Filename | UTF-8 encoded bytes |
| 3 | File size | 8-byte unsigned integer, big-endian (`!Q`) |
| 4 | File contents | Binary data, transmitted in blocks of up to 4096 bytes |
| 5 | Server confirmation | UTF-8 text returned to the client |

The receiver uses an exact-length read function for metadata and tracks the remaining file bytes to detect an interrupted transfer. It extracts the base filename before saving the file.

## ⚙️ Network Configuration

| Parameter | DNS Simulation | UDP Communication | TCP File Transfer |
|---|---|---|---|
| Client destination | `127.0.0.1` | `127.0.0.1` | `127.0.0.1` |
| Server bind address | `127.0.0.1` | `127.0.0.1` | `0.0.0.0` |
| Port | 5000 | 5001 | 5001 |
| Address family | `AF_INET` | `AF_INET` | `AF_INET` |
| Socket type | `SOCK_STREAM` | `SOCK_DGRAM` | `SOCK_STREAM` |
| Transport | TCP | UDP | TCP |

TCP and UDP use separate transport namespaces, so their shared port number 5001 does not itself create a port conflict.

## 🚀 How to Run

### Prerequisites

- Python 3 installed.
- Visual Studio Code or another terminal environment.
- Working system name resolution for Experiment 01.

Clone the repository and open the project directory:

```bash
git clone https://github.com/ampellisreecharangoud/Computer-Networks-Lab-Python.git
cd Computer-Networks-Lab-Python
```

Alternatively, select **Code → Download ZIP** on GitHub and extract the archive. Open two terminals in the project directory. Start the server first, then its corresponding client.

### Experiment 01 — DNS Client-Server Simulation

**Terminal 1 — Server**

```bash
python3 server.py
```

**Terminal 2 — Client**

```bash
python3 client.py
```

Enter a domain such as `google.com`. The client displays the IP addresses returned by the server. Results may vary with the network and resolver. Stop the server with `Ctrl+C` when finished.

### Experiment 02 — UDP Client-Server Communication

**Terminal 1 — Server**

```bash
python3 udp_server.py
```

**Terminal 2 — Client**

```bash
python3 udp_client.py
```

Enter a message such as `Hello Server`. The client receives the server's response. Enter `exit` to stop the exchange.

### Experiment 03 — TCP File Transfer

**Terminal 1 — Server**

```bash
python3 tcp_server.py
```

**Terminal 2 — Client**

```bash
python3 tcp_client.py
```

Enter the full path of an existing file, for example:

```text
/Users/yourname/Desktop/sample.txt
```

Replace the example with your actual file path. When the transfer completes, check the `received_files/` directory in the server's working directory for the received file. The server sends a confirmation to the client. Stop the server using `Ctrl+C`.

For communication between two computers on a trusted local network, change `SERVER_HOST` in `tcp_client.py` to the server computer's IPv4 address. The current implementation is a lab demonstration without authentication or encryption; do not expose it to the public internet. Existing files with the same name may be overwritten.

## 📸 Execution Screenshots

### Experiment 01 — DNS Client Output

![DNS Client Output](CLIENT-OUTPUT.png)

### Experiment 01 — DNS Server Output

![DNS Server Output](SERVER-OUTPUT.png)

### Experiment 02 — UDP Client Output

![UDP Client Output](UDP_CLIENT.png)

### Experiment 02 — UDP Server Output

![UDP Server Output](UDP_SERVER.png)

### Experiment 03 — TCP File Transfer Client Output

![TCP File Transfer Client Output](https://raw.githubusercontent.com/chopparishiva/CN_LAB/main/TCP_CLIENT_OUTPUT.png)

### Experiment 03 — TCP File Transfer Server Output

![TCP File Transfer Server Output](TCP_SERVER_OUTPUT.png)

## 🔍 TCP vs UDP

| Feature | TCP | UDP |
|---|---|---|
| Connection | Connection-oriented | Connectionless |
| Data format | Byte stream | Datagrams |
| Reliability | Reliable, ordered stream while the connection remains functional | No inherent delivery or ordering guarantee |
| Overhead | Generally higher | Generally lower |
| Example applications | Web traffic, file transfer | Real-time media, DNS queries |
| Repository examples | DNS simulation and file transfer | Text message exchange |

Standard DNS supports both UDP and TCP. The DNS experiment here uses a custom TCP-based application.

## 📚 Learning Outcomes

- Python socket programming and client-server architecture.
- Practical differences between TCP and UDP.
- Domain name resolution and IP addressing.
- Binary file handling, serialization and buffered data transfer.
- Application-level confirmation and incomplete-transfer detection.
- Source code organization and technical documentation on GitHub.

## 🔮 Future Enhancements

- Add further Computer Networks laboratory experiments.
- Support multiple simultaneous clients.
- Add transfer progress and speed measurement.
- Verify received files using checksums.
- Add timeouts, stronger error handling and automated tests.
- Introduce authentication, encryption and safer file storage.
- Explore IPv6 and standard DNS wire-format messages.

## 👨‍💻 Author

**AMPELLY SRI CHARAN**  
**Student Roll Number:** 25MVCSDR0183  
**B.Tech — Computer Science and Engineering (Data Science)**  
Aspiring Software Developer

[GitHub Profile](https://github.com/ampellisreecharangoud)

---

⭐ If you find this repository useful, consider giving it a star.

**Learning | Building | Improving**

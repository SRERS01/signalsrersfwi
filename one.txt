### Complete practical use cases for the 7 Python combinations

We'll use your security research workflow as the context: Ubuntu, Android/ADB, firmware analysis, network analysis, and authorized bug bounty testing.

The seven combinations are:

* `subprocess + os`

* `subprocess + pathlib`

* `subprocess + re`

* `subprocess + hashlib`

* `socket + ssl`

* `subprocess + socket`

* `scapy + socket`

For each, I'll explain its purpose, individual responsibilities, practical examples, and security applications.

### 1\. `subprocess + os` — Operating system automation

System interaction

Purpose: Execute external commands and interact with the operating system.

| Module     | Responsibility                       |
| ---------- | ------------------------------------ |
| subprocess | Executes external commands.          |
| os         | Interacts with the operating system. |

### Use cases

* Execute Linux commands.

* Inspect environment variables.

* Check the current working directory.

* Execute installed security utilities.

* Check whether a process succeeds.

* Automate repetitive system tasks.

### Practical example

```python
import os
import subprocess

print("Current directory:", os.getcwd())
print("Username:", os.getenv("USER"))

result = subprocess.run(
    ["uname", "-a"],
    capture_output=True,
    text=True
)

print(result.stdout)
```

Security application: Automate system reconnaissance in your own Linux environment.

### 2\. `subprocess + pathlib` — File and firmware automation

Filesystem analysis

Purpose: Locate files and execute external utilities against them.

| Module     | Responsibility               |
| ---------- | ---------------------------- |
| subprocess | Executes analysis utilities. |
| pathlib    | Locates and manages files.   |

### Use cases

* Locate firmware images.

* Check file existence.

* Inspect file sizes.

* Execute firmware analysis tools.

* Organize extracted files.

* Automate APK analysis.

### Practical example

```python
import subprocess
from pathlib import Path

ROOT = Path.home() / "TECNO_FORENSICS"

firmware = ROOT / "firmware.bin"

if firmware.exists():
    print("Firmware found:", firmware)

    result = subprocess.run(
        ["file", str(firmware)],
        capture_output=True,
        text=True
    )

    print(result.stdout)
else:
    print("Firmware not found")
```

Security application: Inspect your TECNO firmware without writing anything to the phone.

### 3\. `subprocess + re` — Command-output analysis

Pattern recognition

Purpose: Execute programs and extract specific information from their output.

| Module     | Responsibility                |
| ---------- | ----------------------------- |
| subprocess | Executes commands.            |
| re         | Finds matching text patterns. |

### Use cases

* Extract IP addresses.

* Find URLs.

* Identify API endpoints.

* Search command output.

* Extract version numbers.

* Analyze application logs.

### Practical example

```python
import subprocess
import re

result = subprocess.run(
    ["ip", "addr"],
    capture_output=True,
    text=True
)

addresses = re.findall(
    r'\binet\s+(\d+\.\d+\.\d+\.\d+)',
    result.stdout
)

print("IP addresses:", addresses)
```

Security application: Automatically extract information from reconnaissance and diagnostic results.

### 4\. `subprocess + hashlib` — File integrity verification

Integrity checking

Purpose: Execute external utilities and verify whether files have changed.

| Module     | Responsibility                   |
| ---------- | -------------------------------- |
| subprocess | Executes external programs.      |
| hashlib    | Calculates cryptographic hashes. |

### Use cases

* Verify firmware integrity.

* Compare APK files.

* Calculate SHA-256 fingerprints.

* Detect file modifications.

* Verify downloaded files.

* Maintain forensic evidence integrity.

### Practical example

```python
import hashlib
from pathlib import Path

firmware = Path("firmware.bin")

if firmware.exists():
    sha256 = hashlib.sha256()

    with firmware.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    print("SHA256:", sha256.hexdigest())
```

Security application: Verify that a firmware image has not changed between analysis stages.

You can also compare the result with a trusted manufacturer's published hash when available.

### 5\. `socket + ssl` — Secure network communication

Network and TLS

Purpose: Establish network connections and protect communication using TLS.

| Module | Responsibility                                        |
| ------ | ----------------------------------------------------- |
| socket | Creates TCP/UDP network connections.                  |
| ssl    | Provides TLS encryption and certificate verification. |

### Use cases

* Establish TCP connections.

* Establish encrypted connections.

* Verify server certificates.

* Inspect TLS versions.

* Test authorized network services.

* Understand encrypted application communication.

### Practical example

Connect to a public HTTPS service:

```python
import socket
import ssl

hostname = "example.com"
port = 443

context = ssl.create_default_context()

with socket.create_connection(
    (hostname, port)
) as connection:

    with context.wrap_socket(
        connection,
        server_hostname=hostname
    ) as secure_socket:

        print("TLS:", secure_socket.version())
        print("Cipher:", secure_socket.cipher())
```

Security application: Understand TLS connections, certificate validation, and encrypted network communication.

### 6\. `subprocess + socket` — Process and network integration

System and network automation

Purpose: Combine local process execution with network communication.

| Component  | Responsibility                        |
| ---------- | ------------------------------------- |
| subprocess | Starts and manages local programs.    |
| socket     | Communicates with other computers.    |
| TCP        | Provides reliable data transport.     |
| Popen      | Manages a running process.            |
| PIPE       | Captures or connects process streams. |

### Use cases

* Build network diagnostic clients.

* Create local TCP testing services.

* Automate network monitoring.

* Collect diagnostic output.

* Build authorized client/server testing laboratories.

* Monitor communication between applications.

### Safe practical example

Create a local TCP diagnostic server and client without executing remote commands.

Server:

```python
import socket

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.bind(("127.0.0.1", 9000))
server.listen(1)

print("Waiting for connection...")

connection, address = server.accept()

with connection:
    print("Connected:", address)

    data = connection.recv(1024)

    print("Received:", data.decode())

    connection.sendall(b"Diagnostic received")

server.close()
```

Client:

```python
import socket

client = socket.create_connection(
    ("127.0.0.1", 9000)
)

client.sendall(b"Hello diagnostic server")

response = client.recv(1024)

print(response.decode())

client.close()
```

Security application: Understand TCP communication and build a controlled foundation for investigating remote command-execution vulnerabilities.

A reverse shell is a different, security-sensitive combination because it connects remote input to local command execution.

### 7\. `scapy + socket` — Packet construction and network communication

Packet engineering

Purpose: Construct, inspect, and transmit network packets.

| Component | Responsibility                             |
| --------- | ------------------------------------------ |
| scapy     | Constructs and dissects packets.           |
| socket    | Provides network communication interfaces. |
| IP        | Network addressing.                        |
| TCP       | Transport communication.                   |
| UDP       | Datagram communication.                    |
| Ethernet  | Link-layer framing.                        |

### Use cases

* Construct custom packets.

* Inspect packet headers.

* Examine TCP flags.

* Study UDP datagrams.

* Analyze protocol behavior.

* Conduct authorized network testing.

* Understand packet-level communication.

### Practical example: Construct a packet

```python
from scapy.all import IP, TCP

packet = (
    IP(dst="192.0.2.10") /
    TCP(dport=80, flags="S")
)

packet.show()
```

This constructs and displays a TCP SYN packet. It does not transmit it.

`192.0.2.10` is a documentation-only example address.

### Practical example: Inspect a socket

```python
import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

print("Socket family:", client.family)
print("Socket type:", client.type)

client.close()
```

Security application: Understand the difference between packet construction and socket-based communication.

### 8\. Compare all seven combinations

| No. | Combination          | Main responsibility                   | Security field      |
| --- | -------------------- | ------------------------------------- | ------------------- |
| 1   | subprocess + os      | OS command automation                 | System security     |
| 2   | subprocess + pathlib | File and firmware analysis            | Forensics           |
| 3   | subprocess + re      | Pattern extraction                    | Reconnaissance      |
| 4   | subprocess + hashlib | Integrity verification                | Digital forensics   |
| 5   | socket + ssl         | Secure network communication          | Network security    |
| 6   | subprocess + socket  | Process and network integration       | Security automation |
| 7   | scapy + socket       | Packet construction and communication | Network testing     |

### 9\. How they fit into your divide-and-conquer framework

### Three levels of security analysis

1\. Inside a component

Inspect how an individual program or component works.

* `re`

* `struct`

* `hashlib`

* `pathlib`

2\. Between components

Inspect how two programs or systems communicate.

* `socket`

* `ssl`

* `subprocess`

* `scapy`

3\. Across the entire system

Understand how all components interact.

* Process automation

* Network protocols

* Authentication

* File handling

* System architecture

My recommendation: Learn combinations 1–4 first for your firmware and APK analysis, then 5–7 for network protocol analysis. This gives you a foundation for understanding both the internals of a component and the communication between components.

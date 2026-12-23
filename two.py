### Complete combinations of Python subprocess with other modules

The key is understanding that `subprocess` can work with other Python modules to build larger systems.

For your security research, let's classify the combinations by what they accomplish.

### 1\. Process execution combinations

| Combination           | Main purpose                                   | Example application       |
| --------------------- | ---------------------------------------------- | ------------------------- |
| subprocess + os       | Process and OS management                      | System automation         |
| subprocess + sys      | Command execution and runtime control          | CLI security tools        |
| subprocess + pathlib  | Execute commands using file paths              | Firmware analysis         |
| subprocess + re       | Execute commands and analyze text              | Log analysis              |
| subprocess + struct   | Execute utilities and parse binary data        | Firmware inspection       |
| subprocess + json     | Execute commands and process structured output | API/tool automation       |
| subprocess + logging  | Execute and record activities                  | Security audit logs       |
| subprocess + argparse | Build command-line automation                  | Custom security utilities |
| subprocess + tempfile | Execute tools using temporary files            | Safe file processing      |
| subprocess + hashlib  | Execute tools and verify file integrity        | Firmware verification     |

### 2\. Network communication combinations

| Combination            | Main purpose                                  | Example application        |
| ---------------------- | --------------------------------------------- | -------------------------- |
| subprocess + socket    | Process execution and TCP/UDP communication   | Network automation         |
| subprocess + ssl       | Process execution with TLS-related operations | Secure communication tools |
| subprocess + requests  | Execute tools and communicate with HTTP APIs  | API testing                |
| subprocess + urllib    | Execute tools and access URLs                 | Web automation             |
| subprocess + scapy     | Process execution and packet manipulation     | Network testing            |
| subprocess + ftplib    | Process execution and FTP communication       | FTP testing                |
| subprocess + paramiko  | Execute tools and communicate over SSH        | Remote administration      |
| subprocess + websocket | Execute tools and exchange WebSocket messages | WebSocket testing          |

### 3\. Security analysis combinations

| Combination               | Main purpose                                   | Example application        |
| ------------------------- | ---------------------------------------------- | -------------------------- |
| subprocess + hashlib      | Hash calculations                              | File integrity             |
| subprocess + cryptography | Process execution and cryptographic operations | Security verification      |
| subprocess + yara         | Run tools and scan files                       | Malware research           |
| subprocess + sqlite3      | Execute tools and inspect databases            | Database analysis          |
| subprocess + xml.etree    | Process and analyze XML                        | Configuration analysis     |
| subprocess + csv          | Execute and analyze tabular output             | Scan-result processing     |
| subprocess + socket       | Execute and inspect network-related operations | Network diagnostics        |
| subprocess + threading    | Manage multiple processes and threads          | Parallel automation        |
| subprocess + asyncio      | Coordinate asynchronous processes              | Large automation workflows |

### 4\. Reverse-shell-related architecture: understand the components

A reverse shell is a combination of network communication and command execution. In an authorized lab, study its components separately.

| Component          | Responsibility           | Python technology |
| ------------------ | ------------------------ | ----------------- |
| Network addressing | Identify destination     | socket            |
| Transport          | Establish communication  | TCP               |
| Secure transport   | Protect communication    | ssl               |
| Data exchange      | Send and receive data    | socket            |
| Process creation   | Start a local process    | subprocess.Popen  |
| Input handling     | Receive controlled input | stdin             |
| Output handling    | Capture process output   | stdout            |
| Error handling     | Capture errors           | stderr            |
| Process monitoring | Check process status     | poll()            |
| Timeout management | Control execution time   | timeout           |
| Logging            | Record activity          | logging           |

I can explain and demonstrate these components individually using a harmless local client/server lab, rather than provide a working remote command-execution shell.

### 5\. Android and firmware combinations

These are particularly useful for your TECNO investigation.

| Combination               | Purpose                                 |
| ------------------------- | --------------------------------------- |
| subprocess + pathlib + os | Locate and inspect firmware files       |
| subprocess + adb          | Automate Android debugging commands     |
| subprocess + fastboot     | Query bootloader information            |
| subprocess + hashlib      | Verify firmware hashes                  |
| subprocess + struct       | Analyze binary structures               |
| subprocess + re           | Extract information from command output |
| subprocess + tempfile     | Manage temporary extraction files       |
| subprocess + logging      | Record investigation steps              |

### 6\. Visual overview

### Python security automation architecture

Python controller

System layer

os · sys · pathlib · subprocess

Network layer

socket · ssl · scapy · requests

Analysis layer

re · struct · hashlib · yara

Data layer

json · csv · sqlite3 · xml

External systems and security tools

Linux · Android · APIs · Network devices · Firmware

### 7\. What to master first

My suggested learning sequence:

* `subprocess + os` — operating-system interaction.

* `subprocess + pathlib` — filesystem automation.

* `subprocess + re` — output analysis.

* `subprocess + hashlib` — integrity verification.

* `socket + ssl` — network communication.

* `subprocess + socket` — understand how process execution and networking interact.

* `scapy + socket` — network packet construction and communication.

The fundamental principle: Don't confuse a Python module with the system it controls. `subprocess` executes programs; `socket` communicates over networks; `struct` processes binary data; and `re` analyzes text. Combining them gives you a way to build complete security research tools.

# NullChat 🛡️

A minimalist, serverless, decentralized P2P CLI messaging platform featuring End-to-End Encryption (E2EE) and dual-role node connectivity.

## ✨ Features
- **Zero Central Infrastructure:** Direct peer-to-peer connection.
- **End-to-End Encrypted (E2EE):**
  - Ephemeral **X25519** ECDH key exchange for perfect forward secrecy.
  - **HKDF-SHA256** key derivation.
  - **ChaCha20-Poly1305** authenticated message encryption (AEAD).
- **Asynchronous Architecture:** Built on Python's `asyncio` and `websockets`.
- **Race-Condition Safe:** Concurrency-locked dual-role node handling.

## ⚙️ Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YigitOzdemir34/NullChat.git
   cd NullChat
   ```

2. **Run NullChat:**
Windows: Simply double-click NullChat Launcher.bat (or run "NullChat Launcher.bat" in terminal).

Manual / Cross Platform:
1) **Install dependencies:**
 ```bash
 pip install -r requirements.txt
```

2) **Start the node with parameters:**
```bash
python NullChat.py <MY_PORT> <PEER_IP> <PEER_PORT>
```

Example:
```bash
python NullChat.py 8080 192.168.1.50 8081
```
---
*Created in collaboration with Google Gemini.*

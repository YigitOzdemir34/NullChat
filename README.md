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

## ⚙️ Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/NullChat.git](https://github.com/your-username/NullChat.git)
   cd NullChat

---
*Created in collaboration with Google Gemini.*
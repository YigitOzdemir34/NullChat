import asyncio
import websockets
import os
import sys
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

class LulzChatNode:
    def __init__(self, my_port, peer_ip=None, peer_port=None):
        self.my_port = int(my_port)
        self.peer_ip = peer_ip
        self.peer_port = int(peer_port) if peer_port else None
        
        self.private_key = x25519.X25519PrivateKey.generate()
        self.public_key = self.private_key.public_key()
        self.shared_key = None
        self.active_ws = None
        self.lock = asyncio.Lock()

    def derive_key(self, peer_public_bytes):
        peer_pub_key = x25519.X25519PublicKey.from_public_bytes(peer_public_bytes)
        shared_secret = self.private_key.exchange(peer_pub_key)
        return HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'lulzchat-p2p-handshake',
        ).derive(shared_secret)

    async def handle_handshake(self, websocket):
        """Performs X25519 ECDH handshake over the active socket."""
        await websocket.send(self.public_key.public_bytes_raw())
        peer_pub_bytes = await websocket.recv()
        self.shared_key = self.derive_key(peer_pub_bytes)

    async def handle_incoming(self, websocket):
        """Handles incoming connections from peers."""
        async with self.lock:
            if self.active_ws is not None:
                await websocket.close()
                return
            self.active_ws = websocket

        print("\n[+] Incoming connection accepted! Handshaking...")
        try:
            await self.handle_handshake(websocket)
            print("[✔] Secure E2EE Tunnel Established! (Inbound)")
            await self.receive_loop()
        except Exception as e:
            print(f"[-] Connection error: {e}")
            self.active_ws = None

    async def start_listener(self):
        """Starts WebSocket server."""
        async with websockets.serve(self.handle_incoming, "0.0.0.0", self.my_port):
            print(f"[*] Node listening on port {self.my_port}")
            await asyncio.Event().wait()

    async def connect_to_peer(self):
        """Attempts connection to peer, skipping if connection already active."""
        if not self.peer_ip or not self.peer_port:
            return

        uri = f"ws://{self.peer_ip}:{self.peer_port}"
        
        while True:
            if self.active_ws is not None:
                await asyncio.sleep(2)
                continue

            try:
                websocket = await websockets.connect(uri)
                async with self.lock:
                    if self.active_ws is not None:
                        await websocket.close()
                        continue
                    self.active_ws = websocket

                print(f"\n[+] Connected to peer at {uri}! Handshaking...")
                await self.handle_handshake(websocket)
                print("[✔] Secure E2EE Tunnel Established! (Outbound)")
                await self.receive_loop()
                break
            except Exception:
                await asyncio.sleep(2)

    async def receive_loop(self):
        """Listens and decrypts incoming messages."""
        chacha = ChaCha20Poly1305(self.shared_key)
        try:
            async for message in self.active_ws:
                nonce = message[:12]
                ciphertext = message[12:]
                decrypted = chacha.decrypt(nonce, ciphertext, None)
                # Print message cleanly without breaking prompt
                sys.stdout.write(f"\r[Peer]: {decrypted.decode('utf-8')}\n[You]: ")
                sys.stdout.flush()
        except Exception:
            print("\n[-] Peer disconnected.")
            self.active_ws = None
            self.shared_key = None

    async def send_loop(self):
        """Reads input asynchronously and sends encrypted payloads."""
        loop = asyncio.get_running_loop()
        while True:
            msg = await loop.run_in_executor(None, input, "[You]: ")
            if not msg.strip():
                continue
                
            if self.active_ws and self.shared_key:
                try:
                    chacha = ChaCha20Poly1305(self.shared_key)
                    nonce = os.urandom(12)
                    encrypted = chacha.encrypt(nonce, msg.encode('utf-8'), None)
                    await self.active_ws.send(nonce + encrypted)
                except Exception as e:
                    print(f"[-] Failed to send message: {e}")
            else:
                print("[-] Waiting for peer connection...")

    async def run(self):
        await asyncio.gather(
            self.start_listener(),
            self.connect_to_peer(),
            self.send_loop()
        )

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python LulzChat.py <Rx_Port> [Target_IP] [Tx_Port]")
        sys.exit(1)

    my_port = sys.argv[1]
    peer_ip = sys.argv[2] if len(sys.argv) > 2 else None
    peer_port = sys.argv[3] if len(sys.argv) > 3 else None

    node = LulzChatNode(my_port, peer_ip, peer_port)
    try:
        asyncio.run(node.run())
    except KeyboardInterrupt:
        print("\n[*] Exiting LulzChat.")
# server.py
import socket
import struct
import os

HOST = '127.0.0.1'  # localhost
PORT = 5002
CHUNK_SIZE = 4096

def recvall(conn, n):
    """Receive exactly n bytes or raise."""
    data = bytearray()
    while len(data) < n:
        packet = conn.recv(n - len(data))
        if not packet:
            raise ConnectionError("Socket closed before receiving required bytes")
        data.extend(packet)
    return bytes(data)

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind((HOST, PORT))
            s.listen(1)
            print(f"[SERVER] Listening on {HOST}:{PORT}...")
        except OSError as e:
            print(f"[SERVER] Error binding to {HOST}:{PORT}: {e}")
            return

        while True:
            try:
                conn, addr = s.accept()
                with conn:
                    print(f"[SERVER] Connected by {addr}")

                    # 1️⃣ Receive filename length
                    fname_len = struct.unpack('!I', recvall(conn, 4))[0]

                    # 2️⃣ Receive filename
                    filename = recvall(conn, fname_len).decode('utf-8')

                    # 3️⃣ Receive file size
                    filesize = struct.unpack('!Q', recvall(conn, 8))[0]

                    print(f"[SERVER] Receiving '{filename}' ({filesize} bytes)...")

                    # 4️⃣ Receive file content and save
                    received_name = f"received_{filename}"
                    with open(received_name, 'wb') as f:
                        remaining = filesize
                        while remaining > 0:
                            chunk = conn.recv(min(CHUNK_SIZE, remaining))
                            if not chunk:
                                break
                            f.write(chunk)
                            remaining -= len(chunk)

                    p

if __name__ == "__main__":
    start_server()

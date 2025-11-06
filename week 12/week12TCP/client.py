# client.py
import socket
import struct
import os

HOST = '127.0.0.1'  # same machine
PORT = 5002
CHUNK_SIZE = 4096

def send_file(filename):
    if not os.path.exists(filename):
        print(f"[CLIENT] File '{filename}' not found.")
        return

    filesize = os.path.getsize(filename)
    print(f"[CLIENT] Connecting to {HOST}:{PORT}...")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f"[CLIENT] Connected. Sending '{filename}' ({filesize} bytes)...")

        # 1️⃣ Send filename length
        fname_bytes = filename.encode('utf-8')
        s.sendall(struct.pack('!I', len(fname_bytes)))

        # 2️⃣ Send filename
        s.sendall(fname_bytes)

        # 3️⃣ Send file size
        s.sendall(struct.pack('!Q', filesize))

        # 4️⃣ Send file content
        with open(filename, 'rb') as f:
            while True:
                chunk = f.read(CHUNK_SIZE)
                if not chunk:
                    break
                s.sendall(chunk)

        print(f"[CLIENT] File '{filename}' sent successfully.")

if __name__ == "__main__":
    filename = input("Enter the filename to send: ").strip()
    send_file(filename)

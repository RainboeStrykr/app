import socket
import threading

def handle_client(conn):
    with open("received_file.txt", "wb") as f:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            f.write(data)
    conn.close()
    print("File received successfully.")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 5000))
    server.listen(1)
    print("Server is listening on port 5000...")
    conn, addr = server.accept()
    print("Connection established with", addr)
    handle_client(conn)

threading.Thread(target=start_server).start()

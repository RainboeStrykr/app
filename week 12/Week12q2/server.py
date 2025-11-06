import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('localhost', 5100))
print("UDP server is running and waiting for messages...")

while True:
    data, addr = server_socket.recvfrom(1024)
    message = data.decode()
    print(f"Server received: {message}")

    if message.lower() == "exit":
        print("Server shutting down.")
        break

    reply = f"Echo: {message}"
    server_socket.sendto(reply.encode(), addr)

server_socket.close()
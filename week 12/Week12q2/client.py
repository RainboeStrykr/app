import socket

def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    print("UDP client started. Type messages (type 'exit' to quit):")

    while True:
        message = input("You: ")
        if not message.strip():
            continue  

        client_socket.sendto(message.encode(), ('localhost', 5100))

        if message.lower() == "exit":
            print("Client exiting.")
            break

        data, _ = client_socket.recvfrom(1024)
        print("Client received:", data.decode())

    client_socket.close()

if __name__ == "__main__":
    main()
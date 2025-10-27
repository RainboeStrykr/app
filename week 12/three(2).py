import socket
import threading

def send_file():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("localhost", 5000))
    
    with open("sample.txt", "rb") as f:
        data = f.read(1024)
        while data:
            client.send(data)
            data = f.read(1024)
    client.close()
    print("File sent successfully.")

threading.Thread(target=send_file).start()

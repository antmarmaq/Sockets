import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Awaiting connection...")

conn, addr = server.accept()
print(f"Client connected: {addr}")

while True:
    message = conn.recv(1024).decode()

    if not message or message.lower() == "salir":
        break

    print(f"Cliente: {message}")

    response = input("Tú: ")
    conn.send(response.encode())

conn.close()
server.close()
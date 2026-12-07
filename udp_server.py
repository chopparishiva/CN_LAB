import socket

HOST = "127.0.0.1"
PORT = 5001

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind((HOST, PORT))

print("UDP Server is running...")
print("Waiting for client messages...")

while True:
    data, client_address = server.recvfrom(1024)

    message = data.decode()
    print("Client:", message)

    reply = "Message received by server"
    server.sendto(reply.encode(), client_address)

    if message.lower() == "exit":
        print("Client disconnected.")
        break

server.close()
import socket
HOST = "127.0.0.1"
PORT = 5001

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("UDP Client Started")

while True:
    message = input("Enter message: ")

    client.sendto(message.encode(), (HOST, PORT))

    data, server_address = client.recvfrom(1024)

    print("Server:", data.decode())

    if message.lower() == "exit":
        break

client.close()
import socket

HOST = "127.0.0.1"
PORT = 5000


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)

        print("DNS Server is running...")
        print("Waiting for client connection...")

        try:
            while True:
                client_socket, address = server_socket.accept()
                with client_socket:
                    print("Connected to:", address)

                    try:
                        data = client_socket.recv(1024)
                        domain = data.decode("utf-8").strip()
                        print("Received domain:", domain)

                        if not domain:
                            response = "Error: Domain name cannot be empty."
                        else:
                            ip_addresses = socket.gethostbyname_ex(domain)[2]
                            if ip_addresses:
                                response = "IP Address(es): " + ", ".join(ip_addresses)
                            else:
                                response = "No IP address found."

                    except socket.gaierror:
                        response = "Error: Domain name could not be resolved."
                    except UnicodeDecodeError:
                        response = "Error: Invalid query received."

                    client_socket.sendall(response.encode("utf-8"))
                    print("Response sent:", response)

        except KeyboardInterrupt:
            print("\nDNS Server stopped.")


if __name__ == "__main__":
    main()
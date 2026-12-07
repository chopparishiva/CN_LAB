# CN Lab Socket Programs

This folder contains simple Python client/server programs demonstrating TCP and UDP sockets.

## Requirements

- Python 3

## TCP DNS lookup

The TCP server accepts a domain name and returns its IPv4 address(es), using the system's DNS resolver. Both programs use `127.0.0.1` and port `5000`.

1. In one terminal, start the server:

   ```powershell
   python First_program_server.py
   ```

2. In another terminal, run the client and enter a domain name:

   ```powershell
   python First_program_client.py
   ```

## UDP message exchange

The UDP server responds to each message with a confirmation. Both programs use `127.0.0.1` and port `5001`.

1. In one terminal, start the server:

   ```powershell
   python udp_server.py
   ```

2. In another terminal, run the client:

   ```powershell
   python udp_client.py
   ```

Enter `exit` in the UDP client to stop the exchange.

These examples bind to the local loopback address, so they are intended for testing on one computer.

## Screenshots

### TCP DNS lookup

![TCP client resolving a domain](screenshots/tcp-client.jpeg)

![TCP server response](screenshots/tcp-server.jpeg)

### UDP message exchange

![UDP client](screenshots/udp-client.png)

![UDP server](screenshots/udp-server.png)

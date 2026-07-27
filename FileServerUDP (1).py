import socket
import os

# Server IP address
HOST = "127.0.0.1"

# UDP port number
PORT = 59

# Create UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind socket to IP address and port
server_socket.bind((HOST, PORT))

print("UDP Server is listening on port", PORT)

while True:

    # Receive file name from client
    data, client_address = server_socket.recvfrom(1024)

    # Convert received bytes into string
    file_name = data.decode().strip()

    print("Client requested:", file_name)

    # Check whether file exists
    if os.path.exists(file_name):

        # Open file in binary read mode
        with open(file_name, "rb") as file:

            # Read file in chunks
            while True:

                data = file.read(1024)

                # End of file
                if not data:
                    break

                # Send data to client
                server_socket.sendto(data, client_address)

        print("File sent successfully")

    else:

        # Send error message
        message = "File not found"
        server_socket.sendto(message.encode(), client_address)

        print("File not found")

    print("Request completed\n")
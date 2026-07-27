import socket
import os

# Server IP address
HOST = "127.0.0.1"

# Port number
PORT = 56

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to IP address and port
server_socket.bind((HOST, PORT))

# Listen for clients
server_socket.listen()

print("Server is listening on port", PORT)

while True:

    # Accept client connection
    client_socket, client_address = server_socket.accept()

    print("Client connected:", client_address)

    # Receive file name from client
    file_name = client_socket.recv(1024).decode().strip()

    print("Client requested:", file_name)

    # Check whether file exists
    if os.path.exists(file_name):

        # Open file in binary read mode
        with open(file_name, "rb") as file:

            # Read file contents
            data = file.read()

            # Send file contents to client
            client_socket.sendall(data)

        print("File sent successfully")

    else:

        # Send error message if file does not exist
        message = "File not found"
        client_socket.sendall(message.encode())

        print("File not found")

    # Close connection with current client
    client_socket.close()

    print("Connection closed\n")
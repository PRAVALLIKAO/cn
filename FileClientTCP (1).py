import socket
import os

# Server IP address
SERVER_ADDRESS = "127.0.0.1"

# Server port
PORT = 56

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect((SERVER_ADDRESS, PORT))

print("Connected to server")

# Ask user for file name
file_name = input("Enter file name: ")

# Send file name to server
client_socket.sendall((file_name + "\n").encode())

# Create output file name
output_file = "received_" + os.path.basename(file_name)

# Receive file from server
with open(output_file, "wb") as file:

    while True:

        data = client_socket.recv(1024)

        if not data:
            break

        file.write(data)

print("File received successfully")
print("Saved as:", output_file)

# Close connection
client_socket.close()
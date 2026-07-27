import socket
import os

# Server IP address
SERVER_ADDRESS = "127.0.0.1"

# UDP port number
PORT = 59

# Create UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Ask user for file name
file_name = input("Enter file name: ")

# Send file name to server
client_socket.sendto(
    file_name.encode(),
    (SERVER_ADDRESS, PORT)
)

# Create output file
output_file = "received_" + os.path.basename(file_name)

# Open output file
with open(output_file, "wb") as file:

    # Receive file data
    data, server_address = client_socket.recvfrom(1024)

    # Write received data
    file.write(data)

print("File received successfully")
print("Saved as:", output_file)

# Close socket
client_socket.close()
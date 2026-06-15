import socket

HOST = "HIDDEN"   
PORT = HIDDEN      

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

client.sendall("Hello from client!")

data = client.recv(1024)

print("Received from server:", data.decode())

client.close()
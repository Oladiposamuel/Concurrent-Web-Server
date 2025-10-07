from socket import *
import sys

if len(sys.argv) != 4:
    print("Usage: python webClient.py serverHost serverPort filename")
    sys.exit(1)

serverHost = sys.argv[1]
serverPort = int(sys.argv[2])
filename = sys.argv[3]

clientSocket = socket(AF_INET, SOCK_STREAM)

clientSocket.connect((serverHost, serverPort))

request = f"GET /{filename} HTTP/1.1".encode()

clientSocket.send(request)

response = clientSocket.recv(1024)
response = response.decode()
print(f"response: {response}")
#clientSocket.close()

from socket import *
import sys
import threading

def handle_client(connectionSocket, addr):
    try:
        request = connectionSocket.recv(1024).decode()
        print(f"Request from {addr}")
        
        try:
            filename = request.split()[1]
        except IndexError:
            filename = '/'
        
        if filename == '/':
            connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())
            connectionSocket.send("<html><body><p>Home Page</p></body></html>\r\n".encode())
        else:
            try:
                with(open(filename[1:], 'r')) as f:
                    outputdata = f.read()
                    connectionSocket.send("HTTP/1.1 200 OK\r\n\r\n".encode())
                    connectionSocket.sendall(outputdata.encode())  
            except FileNotFoundError:
                connectionSocket.send("HTTP/1.1 404 Not Found\r\n\r\n".encode())
                connectionSocket.send("<html><body><h1>404 Not Found</h1></body></html>\r\n".encode())
                
    except Exception as e:
        print(f"Error handling client {addr}: {e}")

def main():
    serverPort = 12000
    serverSocket = socket(AF_INET, SOCK_STREAM)
    serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1) # Allow quick restart
    serverSocket.bind(('', serverPort))
    serverSocket.listen(5) # Listen for up to 5 queued connections
    
    print(f"Server is ready to serve on port {serverPort}...")
    
    try:
        while True:
            connectionSocket, addr = serverSocket.accept()
            # Start a new thread to handle the client
            client_thread = threading.Thread(target=handle_client, args=(connectionSocket, addr))
            client_thread.daemon = True
            client_thread.start()
    except KeyboardInterrupt:
        print("Shutting down server...")
    
if __name__ == "__main__":
    main()
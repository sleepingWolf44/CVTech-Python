import socket

HOST = '127.0.0.1'   # Localhost
PORT = 5000          # Port to listen on

def start_server():
    # Create socket
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind to address
    server.bind((HOST, PORT))

    # Listen for connections
    server.listen(1)
    print(f"Server listening on {HOST}:{PORT}...")

    while True:
        conn, addr = server.accept()
        print(f"Connected by {addr}")

        # Receive data
        data = conn.recv(1024).decode()
        print(f"Received: {data}")

        # Send response
        response = f"Server received: {data}"
        conn.sendall(response.encode())

        conn.close()

if __name__ == "__main__":
    start_server()
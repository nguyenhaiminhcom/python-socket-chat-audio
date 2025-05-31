import socket
class TCPClient:
    def __init__(self, server_ip, port):
        self.server_ip = server_ip
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def connect(self):
        self.sock.connect((self.server_ip, self.port))

    def send(self, data):
        self.sock.sendall(data.encode())

    def receive_loop(self):
        while True:
            try:
                data = self.sock.recv(1024)
                if not data:
                    print("Disconnected from server.")
                    break
                print(data.decode())
            except Exception as e:
                print("TCP Receive Error:", e)
                break

    def close(self):
        self.sock.close()
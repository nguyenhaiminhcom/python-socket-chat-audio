import socket
class UDPClient:
    def __init__(self, server_ip, port):
        self.server_ip = server_ip
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def send(self, data):
        self.sock.sendto(data.encode(), (self.server_ip, self.port))

    def send_bytes(self, data_bytes):
        self.sock.sendto(data_bytes, (self.server_ip, self.port))

    def close(self):
        self.sock.close()
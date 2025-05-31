import socket
import threading

TCP_IP = '0.0.0.0'
TCP_PORT = 9000
UDP_IP = '0.0.0.0'
UDP_PORT = 9001

tcp_clients = []
udp_clients = set()
lock = threading.Lock()

def tcp_client_thread(conn, addr):
    print(f"TCP Client connected: {addr}")
    with conn:
        while True:
            try:
                data = conn.recv(1024)
                if not data:
                    break
                msg = data.decode()
                print(f"Chat from {addr}: {msg}")
                # Broadcast chat message to all TCP clients
                with lock:
                    for client in tcp_clients:
                        if client != conn:
                            try:
                                client.sendall(f"{addr}: {msg}".encode())
                            except:
                                pass
            except ConnectionResetError:
                break
    print(f"TCP Client disconnected: {addr}")
    with lock:
        tcp_clients.remove(conn)

def udp_listener():
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_sock.bind((UDP_IP, UDP_PORT))
    print(f"UDP audio server listening on {UDP_IP}:{UDP_PORT}")
    while True:
        data, addr = udp_sock.recvfrom(4096)
        # Lưu client gửi audio
        with lock:
            udp_clients.add(addr)
        # Phát lại audio cho tất cả client trừ người gửi
        with lock:
            for client_addr in udp_clients:
                if client_addr != addr:
                    udp_sock.sendto(data, client_addr)

def tcp_server():
    tcp_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    tcp_sock.bind((TCP_IP, TCP_PORT))
    tcp_sock.listen(5)
    print(f"TCP chat server listening on {TCP_IP}:{TCP_PORT}")
    while True:
        conn, addr = tcp_sock.accept()
        with lock:
            tcp_clients.append(conn)
        threading.Thread(target=tcp_client_thread, args=(conn, addr), daemon=True).start()

if __name__ == '__main__':
    threading.Thread(target=udp_listener, daemon=True).start()
    tcp_server()

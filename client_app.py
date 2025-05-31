import threading
from udp_client import UDPClient
from tcp_client import TCPClient
from audio_sender import AudioSender
class ClientApp:
    def __init__(self, server_ip, tcp_port, udp_port, group_id):
        self.group_id = group_id
        self.tcp_client = TCPClient(server_ip, tcp_port)
        self.udp_client = UDPClient(server_ip, udp_port)
        self.audio_sender = None

    def start(self):
        self.tcp_client.connect()
        self.tcp_client.send(self.group_id)

        threading.Thread(target=self.tcp_client.receive_loop, daemon=True).start()
        self.udp_client.send(self.group_id)

        self.command_loop()

    def command_loop(self):
        while True:
            msg = input("Enter message ('/audio' to start voice, '/stopaudio' to stop voice, '/exit' to quit): ").strip()

            if msg == "/audio":
                if self.audio_sender is None or not self.audio_sender.is_alive():
                    self.audio_sender = AudioSender(self.udp_client)
                    self.audio_sender.start()
                else:
                    print("Audio is already sending.")

            elif msg == "/stopaudio":
                if self.audio_sender and self.audio_sender.is_alive():
                    self.audio_sender.stop()
                    self.audio_sender.join()
                    self.audio_sender = None
                else:
                    print("Audio is not sending.")

            elif msg == "/exit":
                if self.audio_sender and self.audio_sender.is_alive():
                    self.audio_sender.stop()
                    self.audio_sender.join()
                self.shutdown()
                break

            else:
                self.tcp_client.send(msg)

    def shutdown(self):
        self.tcp_client.close()
        self.udp_client.close()
        print("Client shutdown.")
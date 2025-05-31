import sys
import socket
import threading
import wave
from client_app import ClientApp

def write_wav_file(filename, audio_data):
    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2) 
        wf.setframerate(44100)
        wf.writeframes(audio_data)

def receive_audio(udp_port):
    try:
        udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        udp_sock.bind(('0.0.0.0', udp_port))
        print(f"[UDP] Listening for audio on port {udp_port}")

        audio_buffer = bytearray()
        file_counter = 1
        print("[+] Bắt đầu nhận audio từ UDP...")

        while True:
            
            data, _ = udp_sock.recvfrom(4096)
            print(f"[UDP] Received {len(data)} bytes of audio data")
            audio_buffer.extend(data)

            if len(audio_buffer) >= 44100 * 2 * 5:
                filename = f"client_audio_{file_counter}.wav"
                write_wav_file(filename, audio_buffer)
                print(f"[+] Ghi file {filename}")
                audio_buffer.clear()
                file_counter += 1
    except Exception as e:
        print(f"[UDP] Error in receive_audio: {e}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python client.py <group_id>")
        sys.exit(1)

    group_id = sys.argv[1]
    SERVER_IP = '3.239.32.33'
    TCP_PORT = 9000
    UDP_PORT = 9001

    threading.Thread(target=receive_audio, args=(UDP_PORT,), daemon=True).start()

    # Khởi động app chat
    app = ClientApp(SERVER_IP, TCP_PORT, UDP_PORT, group_id)
    app.start()

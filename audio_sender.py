
import threading
import pyaudio

class AudioSender(threading.Thread):
    def __init__(self, udp_client):
        super().__init__(daemon=True)
        self.udp_client = udp_client
        self.running = threading.Event()
        self.pyaudio_instance = pyaudio.PyAudio()
        self.stream = None

    def run(self):
        self.running.set()
        self.stream = self.pyaudio_instance.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=44100,
            input=True,
            frames_per_buffer=1024
        )
        print("Start sending audio...")
        try:
            while self.running.is_set():
                data = self.stream.read(1024, exception_on_overflow=False)
                self.udp_client.send_bytes(data)
        except Exception as e:
            print("Audio sending error:", e)
        finally:
            self.stop()

    def stop(self):
        self.running.clear()
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        self.pyaudio_instance.terminate()
        print("Stopped sending audio.")
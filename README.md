# TCP Chat and UDP Audio Relay

A Python client and server for exchanging text over TCP and relaying microphone audio over UDP. The client also records received audio as WAV files; the server and client use fixed ports, and the client server address is currently set in code.

## Features

- Accepts TCP client connections and broadcasts each received text message to the other connected clients (`chat_video.py`).
- Receives UDP datagrams and forwards each packet to other UDP sender addresses it has seen (`chat_video.py`).
- Sends a group identifier when the client starts, sends typed messages over TCP, and provides `/audio`, `/stopaudio`, and `/exit` commands (`client_app.py`).
- Captures mono 16-bit audio at 44.1 kHz from the local microphone and sends it over UDP while audio sending is active (`audio_sender.py`).
- Buffers incoming UDP audio and writes it to sequential WAV files in approximately five-second chunks (`chat_video_client.py`).

## Tech stack

- Python 3
- TCP and UDP sockets from the Python standard library
- Threads for concurrent server handling and audio capture
- PyAudio 0.2.14 for microphone input
- `wave` module for WAV file output

## Project structure

```text
.
├── audio_sender.py       Microphone capture and UDP audio sending
├── chat_video.py         TCP chat and UDP audio relay server
├── chat_video_client.py  Client entry point and received-audio WAV writer
├── client_app.py         Client command loop and TCP/UDP coordination
├── tcp_client.py         TCP connection, sending, and receive loop
├── udp_client.py         UDP datagram sender
└── requirements.txt      Python dependency pin
```

## Getting started

1. Use Python 3. Create and activate a virtual environment if desired.
2. Install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. On the server machine, start the relay:

   ```bash
   python chat_video.py
   ```

4. On each client machine, start the client with a group identifier:

   ```bash
   python chat_video_client.py <group_id>
   ```

The server listens on TCP port 9000 and UDP port 9001. The client uses the same ports and has its server IP set in `chat_video_client.py`; edit that constant to point to the server before running it elsewhere. Audio capture requires a working microphone and PyAudio support on the platform. These commands have not been run as part of preparing this README.

## Notes

- The group identifier is sent to the TCP server and as one UDP datagram, but the server code does not use it to separate client groups.
- The server relays audio packets but does not receive or play them as microphone audio; the client writes packets it receives into WAV files.
- The client binds its audio receiver to UDP port 9001, which is also the port used by the server for listening. Running server and client on the same machine may therefore conflict.
- No authentication or encryption is implemented in the socket code.

More projects: https://nguyenhaiminh.com

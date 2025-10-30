import socket
import json
from datetime import datetime
import threading

HOST = 'localhost'
PORT = 5000
LOG_FILE = "logs.txt"

def handle_client(conn, addr):
    print(f"[Server] Conexiune noua de la {addr}")
    with conn:
        buffer = ""
        while True:
            data = conn.recv(1024)
            if not data:
                print(f"[Server] Conexiune inchisa de {addr}")
                break
            buffer += data.decode()

            while "\n" in buffer:
                msg, buffer = buffer.split("\n", 1)
                try:
                    record = json.loads(msg)
                    timestamp = record["timestamp"]
                    unit = record["unit"]
                    value = record["value"]
                    sensor_id = record["sensor_id"]

                    log_line = f"{timestamp} | Senzor {sensor_id} | {unit}={value}\n"
                    with open(LOG_FILE, "a") as f:
                        f.write(log_line)
                    print(f"[Server] Inregistrat {log_line.strip()}")

                except json.JSONDecodeError:
                    print(f"[Server] Eroare: mesaj invalid -> {msg}")

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[Server] Asculta pe {HOST}:{PORT}")
        print(f"[Server] Log salvat in {LOG_FILE}")

        with open(LOG_FILE, "w") as f:
            f.write("=== Log Server ====\n")

        while True:
            conn, addr = s.accept()
            client_thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            client_thread.start()

if __name__ == "__main__":
    start_server()





import socket
import json
import random
import time
from datetime import datetime

SERVER_IP = ''
SERVER_PORT = 5000
SENSOR_ID = 1
UNIT = "Celsius"

def main():
    while True:
        try:
            print(f"[Sensor {SENSOR_ID}] Conectare la server...")
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((SERVER_IP, SERVER_PORT))
                print(f"[Sensor {SENSOR_ID}]")

                local_data = []
                last_send_time = time.time()

                while True:
                    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
                    value = round(random.uniform(-30,30),2)
                    local_data.append({
                        "timestamp": timestamp,
                        "value": value,
                        "unit": UNIT,
                        "sensor_id": SENSOR_ID
                    })
                    print(f"[Sensor {SENSOR_ID}] Masuratoare: {timestamp}, {value}, {UNIT}")

                    if time.time() - last_send_time >= random.uniform(1,5):
                        for record in local_data:
                            msg = json.dumps(record) + "\n"
                            s.sendall(msg.encode())
                        print(f"[Senzor {SENSOR_ID}] A trimis {len(local_data)} valori la server.")
                        local_data.clear()
                        last_send_time = time.time()

                    time.sleep(2)
        except (ConnectionRefusedError, OSError):
            print("[Senzor] serverul nu e disponibil, reincerc in 5 secunde...")
            time.sleep(5)
        except KeyboardInterrupt:
            print("[Senzor] Oprit manual")
            break

if __name__ == "__main__":
    main()
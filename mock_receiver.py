import socket
import json


def start_mock_receiver(host='127.0.0.1', port=5000):
    # 1. Create a TCP/IP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Allow immediate reuse of the port after closing
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # 2. Bind the socket to the address and port
        s.bind((host, port))

        # 3. Listen for incoming connections
        s.listen()
        print(f"Mock Receiver listening on {host}:{port}...")

        while True:
            # 4. Wait for a connection
            conn, addr = s.accept()
            with conn:
                print(f"\nConnected by {addr}")

                # 5. Receive the data
                data = conn.recv(1024)  # Buffer size of 1024 bytes
                if not data:
                    break

                try:
                    # 6. Decode bytes and parse JSON
                    decoded_data = data.decode('utf-8')
                    message_dict = json.loads(decoded_data)

                    print("--- Data Received ---")
                    print(f"Raw String: {decoded_data}")
                    print(f"Parsed Dict: {message_dict}")
                    print(f"Target Number: {message_dict.get('No')}")
                    print(f"relative x: {message_dict.get('x')}")
                    print(f"relative y: {message_dict.get('y')}")

                except json.JSONDecodeError:
                    print("Error: Received data was not valid JSON.")
                except Exception as e:
                    print(f"Error processing data: {e}")


if __name__ == "__main__":
    start_mock_receiver()
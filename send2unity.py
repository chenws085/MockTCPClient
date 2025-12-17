import socket
import json
import time


def send_json_message(message_dict, host='127.0.0.1', port=5000):
    """
    Sends a dictionary as a JSON-encoded string to a specified server.
    """
    # 1. Create a socket object (TCP/IPv4)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            # 2. Connect to the server
            s.connect((host, port))

            # 3. Convert dictionary to JSON string and encode to bytes
            json_data = json.dumps(message_dict)
            s.sendall(json_data.encode('utf-8'))

            print(f"Successfully sent: {json_data}")
            return True

        except ConnectionRefusedError:
            print(f"Error: Connection refused at {host}:{port}. Is the server running?")
        except Exception as e:
            print(f"An error occurred: {e}")

        return False


# --- Example Usage ---
if __name__ == "__main__":
    # Your specific data format
    test_data = {
        "No": 1,
        "x": 0.25,
        "y": -0.25
    }

    # Trigger the function
    send_json_message(test_data)
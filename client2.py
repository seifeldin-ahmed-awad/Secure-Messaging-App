from RSA_generator import RSA_generator
from HMAC import HMAC
import AES_generator
import threading
import socket

HOST = "localhost"
PORT = 10000


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))


PRIVATE_KEY, PUBLIC_KEY = RSA_generator.generate_keys()

client.send(f"{PUBLIC_KEY[0]}:{PUBLIC_KEY[1]}".encode())

F_PUBLIC_KEY = client.recv(1024).decode()
p = F_PUBLIC_KEY.split(":")

e = int(p[0])
n = int(p[1])

akd = client.recv(1024).decode()
ak = int(akd)

AES_KEY = RSA_generator.RSA_decrypt(ak, PRIVATE_KEY[0], PRIVATE_KEY[1])

AES_KEY = AES_KEY[-16:]

print(f"Handshake complete. Received Session Key: {AES_KEY}")

def receive():
    while True:
        try:
            package = client.recv(2048)
            if package:
                msg, error = HMAC.unpack(package, AES_KEY)
                if msg:
                    print("Friend: ", msg)
                else:
                    print(f"\n[SECURITY ALERT]: {error}")
                
        except Exception as e:
            break
def send():
    while True:
        message = input("")
        package = HMAC.pack(message, AES_KEY)
        client.send(package)

threading.Thread(target = receive).start()
threading.Thread(target = send).start()
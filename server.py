import socket
import threading

HOST = "localhost"
PORT = 10000

SERVER = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
SERVER.bind((HOST, PORT))

SERVER.listen(2)

clients = []
clients_Keys = {}
handshake = 0

print("Secure Messaging Server")
print("1. Basic Conversation (Secure)")
print("2. MITM Simulator (Tamper with messages)")
choice = input("Select mode: ")

def handle(client):

    while True:
       try:
            message = client.recv(1024)
            if not message:
                break

            if choice == "2":
                if 32 < len(message) < 200:

                
                    modified_message = bytearray(message)
                    
                    modified_message[-1] = (modified_message[-1] ^ 1) 
                    message = bytes(modified_message)

                    print("[MITM]: Message intercepted and tampered with!")

            for c in clients:
                if c != client:
                    c.send(message)
       except:
           clients.remove(client)
           client.close()
           break

print("Waiting for 2 clients...")

while len(clients) < 2:
    client, client_address = SERVER.accept()
    print("Connected: ", client_address)
    clients.append(client)

    public_key = client.recv(1024).decode()
    clients_Keys[client] = public_key
    print(f"Received Public Key from {client_address}")

client1 = clients[0]
client2 = clients[1]

client1.send(clients_Keys[client2].encode())
client2.send(clients_Keys[client1].encode())

print("Public Keys swapped")

threading.Thread(target=handle, args=(client1,)).start()
threading.Thread(target=handle, args=(client2,)).start()

print("Both clients connected. Secure chat started!")
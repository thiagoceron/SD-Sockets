import socket
import threading

def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if message == 'NICK':
                client_socket.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("Ocorreu um erro! Desconectando.")
            client_socket.close()
            break

def send_messages(client_socket, nickname):
    while True:
        message = input('')
        full_message = f"{nickname}: {message}"
        client_socket.send(full_message.encode('utf-8'))

nickname = input("Escolha seu apelido: ")
server_ip = input("Digite o endereço IP do servidor: ")
PORT = 50000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect((server_ip, PORT))
except ConnectionRefusedError:
    print("Não foi possível conectar ao servidor. Verifique o IP e se o servidor está rodando.")
    exit()

receive_thread = threading.Thread(target=receive_messages, args=(client,))
receive_thread.start()

send_messages(client, nickname)
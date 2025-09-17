import socket
import threading

# ---  Funções do Cliente ---

# Função para receber mensagens do servidor (executará em uma thread)
def receber_mensagens(socket_cliente):
    while True:
        try:
            mensagem = socket_cliente.recv(1024).decode('utf-8')
            # Responde ao "protocolo" de apelido do servidor
            if mensagem == 'NICK':
                socket_cliente.send(apelido.encode('utf-8'))
            else:
                print(mensagem)
        except:
            # Em caso de erro, encerra a conexão
            print("Conexão com o servidor perdida.")
            socket_cliente.close()
            break

# Função para capturar input do usuário e enviar ao servidor
def enviar_mensagens(socket_cliente, apelido):
    while True:
        mensagem = input('')
        mensagem_completa = f"{apelido}: {mensagem}"
        socket_cliente.send(mensagem_completa.encode('utf-8'))

# ---  Configuração e Conexão ---
apelido = input("Escolha seu apelido: ")
ip_servidor = input("Digite o IP do servidor: ")
PORTA = 50000

# Instancia o socket do cliente
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    # Tenta se conectar ao servidor
    cliente.connect((ip_servidor, PORTA))
except:
    print("Não foi possível conectar ao servidor.")
    exit()

# ---  Inicialização das Threads ---

# Uma thread para receber mensagens
thread_receber = threading.Thread(target=receber_mensagens, args=(cliente,))
thread_receber.start()

# Enquanto a thread principal cuida do envio de mensagens.
# Isso impede que o programa "trave" esperando por uma ou outra ação.
enviar_mensagens(cliente, apelido)
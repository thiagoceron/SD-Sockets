import socket
import threading

# ---  Configurações Iniciais do Servidor ---
HOST = '0.0.0.0'   # Endereço para escutar em todas as interfaces de rede disponíveis
PORTA = 50000      # Porta de comunicação

# ---  Preparação do Socket do Servidor ---
# Instancia o socket (IPv4, TCP), vincula ao endereço/porta e o coloca em modo de escuta
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind((HOST, PORTA))
servidor.listen()

# Listas para gerenciar os clientes conectados e seus respectivos apelidos
clientes = []
apelidos = []

# ---  Funções Principais ---

# Envia uma mensagem para todos os clientes, menos para quem a enviou
def enviar_para_todos(mensagem, cliente_remetente=None):
    for cliente in clientes:
        if cliente != cliente_remetente:
            try:
                cliente.send(mensagem)
            except:
                # Se o envio falhar, o cliente provavelmente desconectou. Remove-o.
                remover_cliente(cliente)

# Remove um cliente das listas de controle (chamado em caso de desconexão)
def remover_cliente(cliente):
    if cliente in clientes:
        indice = clientes.index(cliente)
        apelido = apelidos[indice]
        
        # Remove o cliente e seu apelido das listas
        clientes.remove(cliente)
        apelidos.remove(apelido)
        
        # Avisa aos demais que o usuário saiu e fecha a conexão
        enviar_para_todos(f'{apelido} saiu do chat!'.encode('utf-8'))
        cliente.close()

# Função que será executada em uma thread para cada cliente
def lidar_com_cliente(cliente):
    while True:
        try:
            # Recebe a mensagem e a retransmite para os outros (broadcast)
            mensagem = cliente.recv(1024)
            if not mensagem: # Se a mensagem for vazia, o cliente desconectou
                remover_cliente(cliente)
                break
            enviar_para_todos(mensagem, cliente)
        except:
            # Se ocorrer um erro, assume que o cliente desconectou
            remover_cliente(cliente)
            break

# ---  Loop Principal do Servidor ---

# Função que aceita novas conexões e dispara uma thread para cada uma
def aceitar_conexoes():
    print("Servidor online.")
    while True:
        # Aguarda uma nova conexão
        cliente, endereco = servidor.accept()
        print(f"Conexão estabelecida com {str(endereco)}")

        # Protocolo simples para obter o apelido do cliente
        cliente.send('NICK'.encode('utf-8'))
        apelido = cliente.recv(1024).decode('utf-8')

        # Adiciona o novo cliente às listas
        apelidos.append(apelido)
        clientes.append(cliente)

        # Informa a todos sobre o novo membro e dá boas-vindas ao cliente
        print(f"Apelido do cliente é {apelido}")
        enviar_para_todos(f"{apelido} entrou no chat!".encode('utf-8'), cliente)
        cliente.send('Conectado ao servidor!'.encode('utf-8'))

        # A parte mais importante: cria e inicia uma nova thread para o cliente.
        # Isso permite que o servidor lide com múltiplos clientes simultaneamente.
        thread = threading.Thread(target=lidar_com_cliente, args=(cliente,))
        thread.start()


if __name__ == "__main__":
    aceitar_conexoes()
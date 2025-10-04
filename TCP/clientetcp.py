import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    value = input("Informe um valor (R$ 10,00): ")
    currency = input("Informe a moeda desejada (dolar, euro): ")
    message = f'R$ {value} {currency}'
    s.sendall(message.encode())
    data = s.recv(1024)
    print(f'Recebido: {data.decode()}')
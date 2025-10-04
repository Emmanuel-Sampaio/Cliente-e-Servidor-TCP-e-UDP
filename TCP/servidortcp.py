import socket
import random

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    conn, addr = s.accept()
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            message = data.decode()
            parts = message.split()
            value = float(parts[1].replace(',', '.'))
            currency = parts[2].lower()

            if currency == 'dolar':
                rate = round(random.uniform(4.5, 5.5), 2)
                converted_value = round(value / rate, 2)
                response = f'O valor convertido para dolar é: $ {converted_value}'
            elif currency == 'euro':
                rate = round(random.uniform(5.0, 6.0), 2)
                converted_value = round(value / rate, 2)
                response = f'O valor convertido para euro é: € {converted_value}'
            else:
                response = 'Moeda não suportada.'
            conn.sendall(response.encode())
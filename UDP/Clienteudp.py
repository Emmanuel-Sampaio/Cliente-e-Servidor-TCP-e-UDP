import socket
import random

HOST = '127.0.0.1'
PORT = 65433

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    while True:
        data, addr = s.recvfrom(1024)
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
        s.sendto(response.encode(), addr)
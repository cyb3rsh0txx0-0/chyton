import socket
import threading
import ssl


contexto=ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
contexto.load_verify_locations('cert.pem')
def resccMsg():
    while True:
        try:
            msg=socCLient.recv(2000).decode('utf-8')
            print(msg)
        except Exception:
            print('CONECTION ERROR---')

def SendMSG():
    while True:
        try:
            mens=input('>>')
            socCLient.send(mens.encode('utf-8'))
            #mens.send(2000).encode('utf-8')
        except Exception:
            print('Conection is broken')

socCLient=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
socCLient = contexto.wrap_socket(socCLient,server_hostname='localhost')

socCLient.connect(('localhost',1234))
print('WELCOME TO ')

print(""" _____  _   ___   _______ _____ _   _ 
/  __ \| | | \ \ / /_   _|  _  | \ | |
| /  \/| |_| |\ V /  | | | | | |  \| |
| |    |  _  | \ /   | | | | | | . ` |
| \__/\| | | | | |   | | \ \_/ / |\  |
 \____/\_| |_/ \_/   \_/  \___/\_| \_/""")
nickname=input('Ingrese nickname :')
socCLient.send((nickname.encode('utf-8')))
soThreadsend=threading.Thread(target=resccMsg)
soThreadrecv=threading.Thread(target=SendMSG)
soThreadrecv.start()
soThreadsend.start()
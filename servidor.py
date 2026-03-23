import socket
import threading
import ssl

contexto=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain('cert.pem','key.pem')

list_client=[]
socketCli=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
socketCli.bind(('localhost',1234))
socketCli.listen(5)

def CLient_magnament(newsocket):
    nick=newsocket.recv(2000).decode('utf-8')
    list_client.append(newsocket)

    while True:
        try:
            msg=newsocket.recv(2000).decode('utf-8')
            if not msg:
                descon=f'{nick} is desconnected ---------------'
                newsocket.close()
                list_client.remove(newsocket)
                for mendesc in list_client:
                    mendesc.send((descon).encode('utf-8'))
                break
            for mens in list_client:
                if mens != newsocket:
                    mens.send((nick +': '+ msg).encode('utf-8'))
        except Exception:
            print('CONNECTION IS BREAK---')
    
while True:
        try:
            (Sock,iptosend)=socketCli.accept()
            Sock=contexto.wrap_socket(Sock,server_side=True)
            socthread=threading.Thread(target=CLient_magnament,args=(Sock,))
            socthread.start()
        except Exception:
            print('The Conection is broken')
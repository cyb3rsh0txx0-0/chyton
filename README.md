## CHYTON -chat cifrado
Un simple chat cliente-servidor en python usando sockets, Threads y cifrado TLS.
construido como proyecto de practica y aprendizaje 


## ¿Que hace ? 
-Acepta multiples clientes simultáneamnete4
-El cliente elige el nickname al conectarse
-Todo el trafico va cifrado en TLS

## Requisitos
-Python3
-OpenSSL (para generar los certificados)

## Configuracion
1.Generar el certificado y la clave privada
-Antes de correr cualquier cosa , genera un certificado automatico :

openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes

(para el caso de practica solo use mi maquina local) asi que en el common Name : localhost
esto genera dos archivos :
-cert.pem -el certificado (se comparte con los clientes)
-key.pem - la clave privada (se queda en el servidor y nunca debe de salir de ahi)

2.Correr el servidor
Python3 servidor.py

3.Correr uno o mas clientes en diferentes terminales (esto si se usa de forma local)
python3 cliente.py

# CHYTON - Chat Cifrado

Un simple chat cliente-servidor en Python usando sockets, Threads y cifrado TLS.
Construido como proyecto de práctica y aprendizaje.

---

## ¿Qué hace?

- Acepta múltiples clientes simultáneamente
- El cliente elige el nickname al conectarse
- Todo el tráfico va cifrado en TLS

---

## Requisitos

- Python 3
- OpenSSL (para generar los certificados)

---

## Configuración

### 1. Generar el certificado y la clave privada

Antes de correr cualquier cosa, genera un certificado autofirmado:

```bash
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes
```

Para el caso de práctica local, en el **Common Name** escribe: `localhost`

Esto genera dos archivos:

- `cert.pem` — el certificado (se comparte con los clientes)
- `key.pem` — la clave privada (se queda en el servidor, nunca debe salir de ahí)

### 2. Correr el servidor

```bash
python3 server.py
```

### 3. Correr uno o más clientes en terminales separadas

```bash
python3 client.py
```

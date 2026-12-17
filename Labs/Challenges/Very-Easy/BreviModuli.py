from Crypto.PublicKey import RSA
from pwn import *
import sage.all

HOST = '154.57.164.78'
PUERTO = 32041

def factor220bits(n):
    # sage.all.factor devuelve una lista de tuplas [(p, 1), (q, 1)]
    factores = [int(f[0]) for f in sage.all.factor(n)]
    return min(factores), max(factores)

conn = remote(HOST, PUERTO)

# Captura la clave pública PEM
conn.recvuntil(b'-----BEGIN PUBLIC KEY-----')
pem_data = b'-----BEGIN PUBLIC KEY-----' + conn.recvuntil(b'-----END PUBLIC KEY-----')

pub_key = RSA.import_key(pem_data)
n, e = pub_key.n, pub_key.e

p, q = factor220bits(n)

phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)

print(f"p={p}, q={q}, d={d}")
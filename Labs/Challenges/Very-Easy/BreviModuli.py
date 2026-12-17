from Crypto.PublicKey import RSA
from pwn import *
import subprocess

HOST = '154.57.164.78'
PUERTO = 32041

def factor220bits(n):
    out = subprocess.check_output(["factor", str(n)], text=True)
    _, factores = out.strip().split(":")
    p, q = [int(x) for x in factores.split()]
    return min(p, q), max(p, q)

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
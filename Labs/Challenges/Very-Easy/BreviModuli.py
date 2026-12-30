from Crypto.PublicKey import RSA
from sympy import factorint
from pwn import *

HOST = '154.57.164.70'
PUERTO = 35954

def factor220bits(n):
    factores = list(factorint(n).keys())
    return min(factores), max(factores)

conn = remote(HOST, PUERTO)

for i in range(5):
    conn.recvuntil(b'-----BEGIN PUBLIC KEY-----')
    pem_data = b'-----BEGIN PUBLIC KEY-----' + conn.recvuntil(b'-----END PUBLIC KEY-----')

    pub_key = RSA.import_key(pem_data)
    n = pub_key.n

    p, q = factor220bits(n)
    print(f"[Ronda {i+1}/5] p={p}, q={q}")

    conn.sendlineafter(b'pumpkin = ', str(p).encode())
    conn.sendlineafter(b'pumpkin = ', str(q).encode())

# Lee todo lo que envía el servidor tras la 5ta ronda (incluyendo la flag)
print(conn.recvall().decode())

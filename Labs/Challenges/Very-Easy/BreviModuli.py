from Crypto.PublicKey import RSA
from sage.all import *

HOST = '154.57.164.70'
PUERTO = 35954

def solve():
    for _ in range(5):
        print(conn.recvline().decode.split()[2])
        conn.recvuntil(b'?\n')
        
        pub_key = RSA.import_key(conn.recvuntil(b'-----END PUBLIC KEY-----\n').decode())
        p, q = factor(pub_key.n)

        conn.sendlineafter(b'pumpkin = ', str(p).encode())
        conn.sendlineafter(b'pumpkin = ', str(q).encode())
        conn.recvline()

    # Lee todo lo que envía el servidor tras la 5ta ronda (incluyendo la flag)
    print(conn.recvall().decode())

if __name__ == '__main__':
    conn = remote(HOST, PUERTO)
    solve()

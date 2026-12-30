from Crypto.PublicKey import RSA
from sage.all import *

HOST = '' # IP goes here.
PUERTO = 1 # Port goes here.

def solve():
    for _ in range(5):
        # Print initial response from the server.
        print(conn.recvline().decode.split()[2])
        conn.recvuntil(b'?\n')

        # Get the pub key.
        pub_key = RSA.import_key(conn.recvuntil(b'-----END PUBLIC KEY-----\n').decode())
        # Get the factor of n. n = p * q
        p, q = factor(pub_key.n)

        # Send the pumpkins (p and q)
        conn.sendlineafter(b'pumpkin = ', str(p).encode())
        conn.sendlineafter(b'pumpkin = ', str(q).encode())
        conn.recvline()

    # Once you finish the 5th round, you will see the flag.
    print(conn.recvall().decode())

if __name__ == '__main__':
    # Connect to the host
    conn = remote(HOST, PUERTO)
    solve()

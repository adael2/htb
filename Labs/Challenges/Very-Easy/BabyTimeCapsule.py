import json
from Crypto.Util.number import long_to_bytes
from pwn import *
from sympy import integer_nthroot
from sympy.ntheory.modular import crt

conn = remote('154.57.164.71', 38395)
rem = []
num = []

# Loop to collect three samples of the time capsule and public key values
for _ in range(3):
    conn.sendline(b'Y')
    # Read the line containing the JSON object
    linea = conn.recvline_contains(b'{').decode()
    # Extract the JSON substring starting from the first '{'
    json_str = linea[linea.index('{') :]
    r = json.loads(json_str)

    # Extract the values from the dictionary and convert them to integers
    c = int(r['time_capsule'], 16)
    n = int(r['pubkey'][0], 16)
    e = int(r['pubkey'][1])

    # Append the extracted values to the respective lists
    rem.append(c)
    num.append(n)

# Close the connection after collecting the required samples
conn.sendline(b'N')
conn.close()

# Use the Chinese Remainder Theorem (CRT) to solve the system of congruences
res = crt(num, rem, check=True)
if res is None:
  raise ValueError('No coprime moduli found; ensure that the moduli are pairwise coprime.')

# The result from CRT is a tuple containing the solution and the modulus
x, _ = res

# Use the integer_nthroot function to compute the e-th root of x
flag_int, exacta = integer_nthroot(x, e)

# Check if the root is exact and print the flag if it is
if exacta:
  print(long_to_bytes(int(flag_int)).decode())
else:
  print('The root is not exact; check if e > 3 or if samples are missing.')

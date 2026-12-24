import ctypes
import struct

# Load the standard library of C in Linux
# WARNING: if you run this in Windows or macOS 
# you may not get the flag.
libc = ctypes.CDLL("libc.so.6")

# Read the encrypted flag
with open("flag.enc", "rb") as f:
    data = f.read()

# Get the first 4 bytes (little-endian) as a seed.
seed = struct.unpack("<I", data[:4])[0]
ciphertext = data[4:]

# Initialize the generator with the same seed.
libc.srand(seed)

flag = bytearray()

for byte in ciphertext:
    # Generate the two rand for every byte in the same order.
    r1 = libc.rand()
    r2 = libc.rand()
    
    # Calculate the offset (last 3 bits of r2)
    shift = r2 & 7
    
    # 1. Reverse rotation (8 bit rotation to the right)
    unrotated = ((byte >> shift) | (byte << (8 - shift))) & 0xFF
    
    # 2. Reversing XOR using the first byte of r1
    original_byte = unrotated ^ (r1 & 0xFF)
    
    flag.append(original_byte)

print(f"Seed found: {seed}")
print(f"Flag: {flag.decode('utf-8', errors='ignore')}")

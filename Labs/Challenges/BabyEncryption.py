
def decryption(msg):
    # Convert the hex string to bytes
    data_bytes = bytes.fromhex(msg)
    # Convert the bytes to a list of integers
    array = list(data_bytes)
    result = ""
    # Calculate the modular inverse of 123 modulo 256
    inverse = pow(123, -1, 256)
    for num in array:
        # Use the modular inverse to decrypt the number
        key = (inverse * (num - 18)) % 256
        # Convert the decrypted number back to a character and append it to the result string
        result += chr(key)
    return result

f = open('msg.enc','r')
ct = decryption(f.buffer.read())
print(ct)
f.close()



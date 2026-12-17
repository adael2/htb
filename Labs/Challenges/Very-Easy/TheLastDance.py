# Copy and paste the encrypted message and encrypted flag from hexadecimal strings "out.txt".
enc_message = bytes.fromhex("<second_line_of_out.txt>")
enc_flag = bytes.fromhex("<third_line_of_out.txt>")

# Define the known plaintext message found in the challenge code.
known_message = (
    b"Our counter agencies have intercepted your messages and a lot "
    b"of your agent's identities have been exposed. In a matter of "
    b"days all of them will be captured"
)

# XOR known plaintext and ciphertext to get the keystream
keystream = bytes(a ^ b for a, b in zip(enc_message, known_message))

# XOR encrypted flag with the keystream
flag = bytes(a ^ b for a, b in zip(enc_flag, keystream))
print(flag.decode())
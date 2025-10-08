key = "ICE"

plaintext = """Burning 'em, if you ain't quick and nimble
I go crazy when I hear a cymbal"""

key_bytes = key.encode("utf-8")
text_bytes = plaintext.encode("utf-8")

ciphertext = ""

for i in range(len(text_bytes)):
    if text_bytes[i] == 10:  # 10 is ASCII for '\n'
        ciphertext += '\n'
    else:
        ciphertext += format(text_bytes[i] ^ key_bytes[i % len(key_bytes)], '02x')

print(ciphertext)
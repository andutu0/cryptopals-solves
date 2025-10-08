text = "1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736"
data = bytes.fromhex(text)
# text_ascii = bytes.fromhex(text)

for key in range(0, 255):
    xored = bytes(b ^ key for b in data)
    text = xored.decode('utf-8', errors='replace')
    print("key = " + hex(key) + " : " + text)

# key = 0x58 : Cooking MC's like a pound of bacon
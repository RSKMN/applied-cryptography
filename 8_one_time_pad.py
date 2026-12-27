import random
import string

def encrypt(text, key):
    result = ""

    for i in range(len(text)):
        p = ord(text[i].upper()) - 65
        k = ord(key[i].upper()) - 65

        c = (p + k) % 26
        result += chr(c + 65)

    return result

def decrypt(cipher, key):
    result = ""

    for i in range(len(cipher)):
        c = ord(cipher[i]) - 65
        k = ord(key[i]) - 65

        p = (c - k) % 26
        result += chr(p + 65)

    return result

text = input("Enter plaintext: ").upper()

key = ''.join(random.choice(string.ascii_uppercase)
              for i in range(len(text)))

cipher = encrypt(text, key)

print("Generated Key:", key)
print("Encrypted:", cipher)
print("Decrypted:", decrypt(cipher, key))
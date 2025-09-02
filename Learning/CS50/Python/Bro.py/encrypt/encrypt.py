import random
import string

print("THIS IS ENCRYPTION FILE")

chars = " " + string.punctuation + string.digits + string.ascii_letters
chars = list(chars)
key = chars.copy()

random.shuffle(key)

#print(f"chars: {chars}")
#print(f"key : {key}")

plain_text = input("Enter a message to encrypt: ")
cipher_text = ""
print()
for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"Original message: {plain_text}")
print(f"Encrypted message: {cipher_text}")




cipher_text = input("Enter a message to decrypt: ")
plain_text = ""
for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"Decrypted message: {plain_text}")
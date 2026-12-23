#excryption program:plain text to cipher text

text = input("Enter plain text: ")
key = int(input("Enter key: "))

cipher = ""

for ch in text:
    if ch.isupper():
        cipher += chr((ord(ch) - 65 + key) % 26 + 65)
    elif ch.islower():
        cipher += chr((ord(ch) - 97 + key) % 26 + 97)
    else:
        cipher += ch

print("Cipher Text:", cipher)
#cipher text to plain text:decryption
cipher = input("Enter cipher text: ")
key = int(input("Enter key: "))

plain = ""

for ch in cipher:
    if ch.isupper():
        plain += chr((ord(ch) - 65 - key) % 26 + 65)
    elif ch.islower():
        plain += chr((ord(ch) - 97 - key) % 26 + 97)
    else:
        plain += ch

print("Plain Text:", plain)
## **Theory: Polyalphabetic Cipher (Encryption and Decryption)**

### **1. Introduction**

Polyalphabetic Cipher is an encryption technique in cryptography in which multiple substitution alphabets are used to encrypt a plaintext. Unlike the Caesar Cipher, which uses only one fixed substitution alphabet, the Polyalphabetic Cipher uses different substitution alphabets based on a secret key.

One of the most commonly used polyalphabetic ciphers is the **Vigenère Cipher**. In this technique, each letter of the plaintext is shifted according to the corresponding letter of the key.

### **2. Encryption**

Encryption is the process of converting plaintext into ciphertext using a secret key.

**Formula:**

\\[ C_i = (P_i + K_i) \bmod 26 \\]

Where:

- \\(C_i\\) = Ciphertext letter position
- \\(P_i\\) = Plaintext letter position
- \\(K_i\\) = Key letter position
- 26 = Total number of English alphabets

**Example:**

Plaintext = `HELLO`

Key = `KEY`

First, repeat the key until it has the same length as the plaintext.

Repeated Key = `KEYKE`

Now, assign numerical values to the letters (A = 0, B = 1, ..., Z = 25).

| Plaintext       | H  | E | L  | L  | O  |
| --------------- | -- | - | -- | -- | -- |
| Plaintext Value | 7  | 4 | 11 | 11 | 14 |
| Key             | K  | E | Y  | K  | E  |
| Key Value       | 10 | 4 | 24 | 10 | 4  |
| Ciphertext      | R  | I | J  | V  | S  |

Encrypted Output

**Ciphertext = RIJVS**

### **3. Decryption**

Decryption is the reverse process of encryption. It converts ciphertext back into the original plaintext using the same secret key.

**Formula:**

\\[ P_i = (C_i - K_i) \bmod 26 \\]

Where:

- \\(P_i\\) = Plaintext letter position
- \\(C_i\\) = Ciphertext letter position
- \\(K_i\\) = Key letter position
- 26 = Total number of English alphabets

**Example:**

Ciphertext = `RIJVS`

Key = `KEYKE`

Now, assign numerical values to the letters (A = 0, B = 1, ..., Z = 25).

| Ciphertext       | R  | I | J  | V  | S  |
| ---------------- | -- | - | -- | -- | -- |
| Ciphertext Value | 17 | 8 | 9  | 21 | 18 |
| Key              | K  | E | Y  | K  | E  |
| Key Value        | 10 | 4 | 24 | 10 | 4  |
| Plaintext        | H  | E | L  | L  | O  |

Decrypted Output

**Plaintext = HELLO**


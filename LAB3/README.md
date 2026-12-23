## **Theory: Rail Fence Cipher (Encryption and Decryption)**

### **1. Introduction**

Rail Fence Cipher is a type of **transposition cipher** used in cryptography. In this technique, the plaintext is written diagonally in a zigzag pattern across a fixed number of rows (rails). After writing the entire plaintext, the letters are read row by row to generate the ciphertext.

In this cipher, the positions of the letters are changed, but the letters themselves remain unchanged.

### **2. Encryption**

Encryption is the process of converting plaintext into ciphertext by arranging the characters in a zigzag pattern using a specified number of rails.

**Example:**

Plaintext = `INSTRUMENTS`

Number of Rails = 3

**Step 1: Arrange the plaintext in a zigzag pattern.**

**I**







**U**











**S**





**N**







**E**















**S**







**M**

















**T**



































Illustrative zigzag layout: 3 rails.

The correct zigzag arrangement is:

```
I   U   N
 N T R M N S
  S   E   T
```

**Step 2: Read the characters row by row.**

- First Rail: IUN
- Second Rail: NTRMNS
- Third Rail: SET

Encrypted Output

**Ciphertext = IUNNTRMNSSET**

### **3. Decryption**

Decryption is the reverse process of encryption. It converts the ciphertext back into the original plaintext by arranging the ciphertext characters into the zigzag pattern using the same number of rails and then reading the characters diagonally.

**Example:**

Ciphertext = `IUNNTRMNSSET`

Number of Rails = 3

**Step 1: Identify the zigzag pattern positions.**

For 11 characters and 3 rails, the number of positions in each rail is:

- First Rail = 3
- Second Rail = 6
- Third Rail = 2

**Step 2: Place the ciphertext characters row by row.**

```
I   U   N
 N T R M N S
  S   E
```

**Step 3: Read the characters in zigzag order.**

The original plaintext is obtained by reading diagonally through the rails.

Decrypted Output

**Plaintext = INSTRUMENTS**


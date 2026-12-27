# Classical Cryptography – Python Programs and Sample Outputs

This document contains the sample console outputs for the eight classical cryptography programs.

> **Note:** Outputs below correspond to the example inputs and keys shown. The One-Time Pad output is one possible run because its key is randomly generated.

---

## 1. Caesar Cipher

**Sample input**
```text
Enter plaintext: HELLO
Enter key: 3
```

**Sample output**
```text
Encrypted: KHOOR
Decrypted: HELLO
```

---

## 2. Monoalphabetic Cipher

**Substitution key:** `QWERTYUIOPASDFGHJKLZXCVBNM`

**Sample input**
```text
Enter plaintext: HELLO
```

**Sample output**
```text
Encrypted: ITSSG
Decrypted: HELLO
```

---

## 3. Playfair Cipher

**Sample input**
```text
Enter key: MONARCHY
Enter plaintext: INSTRUMENTS
```

**Sample output**
```text
Encrypted: GATLMZCLRQXA
```

---

## 4. Hill Cipher

**Key matrix**
```text
3 3
2 5
```

**Sample input**
```text
Enter plaintext: HELP
```

**Sample output**
```text
Encrypted: HIAT
```

---

## 5. Rail Fence Cipher

**Sample input**
```text
Enter plaintext: HELLOWORLD
Enter number of rails: 3
```

**Sample output**
```text
Encrypted: HOLELWRDLO
```

---

## 6. Row Transposition Cipher

**Sample input**
```text
Enter plaintext: HELLOWORLD
Enter key (e.g. 3 1 2): 3 1 2
```

**Sample output**
```text
Encrypted: EORXLHLODWL
```

---

## 7. Polyalphabetic Cipher (Vigenère Cipher)

**Sample input**
```text
Enter plaintext: HELLO
Enter keyword: KEY
```

**Sample output**
```text
Encrypted: RIJVS
Decrypted: HELLO
```

---

## 8. One-Time Pad Cipher

**Sample input**
```text
Enter plaintext: HELLO
```

**Sample output (one possible run)**
```text
Generated Key: XMCKL
Encrypted: EQNVZ
Decrypted: HELLO
```

The generated key and encrypted output will normally be different on each run. The key must be truly random, the same length as the message, kept secret, and never reused for a different message.

---

## Quick Revision Table

| No. | Cipher | Plaintext | Key | Expected ciphertext |
|---:|---|---|---|---|
| 1 | Caesar | HELLO | 3 | KHOOR |
| 2 | Monoalphabetic | HELLO | QWERTYUIOPASDFGHJKLZXCVBNM | ITSSG |
| 3 | Playfair | INSTRUMENTS | MONARCHY | GATLMZCLRQXA |
| 4 | Hill | HELP | `[[3, 3], [2, 5]]` | HIAT |
| 5 | Rail Fence | HELLOWORLD | 3 rails | HOLELWRDLO |
| 6 | Row Transposition | HELLOWORLD | 3 1 2 | EORXLHLODWL |
| 7 | Vigenère | HELLO | KEY | RIJVS |
| 8 | One-Time Pad | HELLO | XMCKL (example) | EQNVZ |

## Important notes

- Caesar, Monoalphabetic, Vigenère, and One-Time Pad examples include both encryption and decryption.
- The supplied Playfair, Hill, Rail Fence, and Row Transposition examples demonstrate encryption only.
- The Playfair implementation treats `I` and `J` as the same letter and uses `X` as a filler where required.
- The Hill implementation uses a 2×2 matrix and pads an odd-length plaintext with `X`.
- The Row Transposition implementation pads the plaintext with `X` to fill the final row.
- These are educational demonstrations of classical ciphers, not modern secure encryption methods.

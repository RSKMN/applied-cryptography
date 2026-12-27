# Applied Cryptography
This repository contains educational Python examples for image steganography, eight classical cryptography ciphers, and a high-level study of methods used in credit and debit card fraud.
These examples demonstrate fundamental concepts only. Classical ciphers and the One-Time Pad implementation are not suitable as modern encryption systems. Do not use the fraud document or these programs to commit or facilitate unauthorized activity.
## Repository contents
The repository is organized in the same order as the topics below:
### 1. Image steganography: LSB, MSB, and PSNR
| File | Purpose |
|---|---|
| [`MSB_LSB_Steganography_PSNR.ipynb`](MSB_LSB_Steganography_PSNR.ipynb) | Jupyter notebook that embeds and extracts text in an RGB image using both MSB and LSB techniques, checks extraction, calculates capacity, MSE, and PSNR, and displays a visual comparison. |
| [`pic2.jpg`](pic2.jpg) | Source RGB image used by the steganography notebook. |
| [`msb_output.png`](msb_output.png) | Example encoded image produced by replacing the most significant bit (bit 7) of each channel value. |
| [`lsb_output.png`](lsb_output.png) | Example encoded image produced by replacing the least significant bit (bit 0) of each channel value. |
The notebook:
- Converts an image to an RGB NumPy array.
- Converts the UTF-8 message to a binary payload.
- Adds a 32-bit length header so the extraction function knows how many bytes to read.
- Embeds the payload by changing bit 7 for MSB steganography or bit 0 for LSB steganography.
- Extracts and decodes the message from both encoded images.
- Calculates MSE and PSNR for each result.
- Compares the original, MSB, and LSB images visually.
**Running the notebook**
```bash
jupyter notebook MSB_LSB_Steganography_PSNR.ipynb
```
Required packages include `Pillow`, `NumPy`, and `Matplotlib`. Save encoded data in PNG format because JPEG compression can change the embedded bits.
### 2. Eight classical encryption methods
The repository provides eight console-based Python programs. Four are substitution ciphers and four are transposition ciphers.
| No. | Cipher | Type | File | Implementation summary |
|---:|---|---|---|---|
| 1 | Caesar Cipher | Substitution | [`1_caesar_cipher.py`](1_caesar_cipher.py) | Shifts each alphabetic character by a numeric key and supports encryption and decryption. |
| 2 | Monoalphabetic Cipher | Substitution | [`2_mono_alphabetic_cipher.py`](2_mono_alphabetic_cipher.py) | Uses a fixed 26-letter substitution key (`QWERTYUIOPASDFGHJKLZXCVBNM`) and supports encryption and decryption. |
| 3 | Playfair Cipher | Substitution | [`3_playfair_cipher.py`](3_playfair_cipher.py) | Builds a 5 x 5 key square, combines plaintext letters into digraphs, and applies Playfair row, column, and rectangle rules. Treats I/J as the same letter. |
| 4 | Hill Cipher | Substitution | [`4_hill_cipher.py`](4_hill_cipher.py) | Multiplies pairs of alphabetic values by a fixed 2 x 2 key matrix modulo 26. It demonstrates encryption and pads odd-length plaintext with `X`. |
| 5 | Rail Fence Cipher | Transposition | [`5_rail_fence_cipher.py`](5_rail_fence_cipher.py) | Arranges plaintext along a zigzag rail pattern and reads the characters rail by rail. |
| 6 | Row Transposition Cipher | Transposition | [`6_row_transposition_cipher.py`](6_row_transposition_cipher.py) | Writes plaintext into a padded table by rows, then reads selected columns in the key's numeric order. |
| 7 | Polyalphabetic Cipher | Substitution | [`7_poly_alphabetic_cipher.py`](7_poly_alphabetic_cipher.py) | Implements a Vigenere-style cipher with a repeating keyword and supports encryption and decryption. |
| 8 | One-Time Pad Cipher | Substitution | [`8_one_time_pad.py`](8_one_time_pad.py) | Generates a random uppercase key, adds it to the plaintext modulo 26, and decrypts with the same key. |
The complete expected console examples and the quick revision table are in [`CIPHER OUTPUTS.md`](CIPHER%20OUTPUTS.md).
**Running a cipher**
```bash
python 1_caesar_cipher.py
python 2_mono_alphabetic_cipher.py
python 3_playfair_cipher.py
python 4_hill_cipher.py
python 5_rail_fence_cipher.py
python 6_row_transposition_cipher.py
python 7_poly_alphabetic_cipher.py
python 8_one_time_pad.py
```
Most programs prompt for plaintext and a key. The One-Time Pad program creates a random key for demonstration, but a real one-time pad requires a cryptographically secure, secret, single-use key that is at least as long as the message.
### 3. Methods and techniques used in credit and debit card fraud
[`methods_techniques_credit_debit_card_fraud.md`](methods_techniques_credit_debit_card_fraud.md) documents the following topics at an awareness and prevention level:
- Phishing, smishing, vishing, and OTP scams.
- Card skimming and shimming.
- Card-not-present fraud.
- Data breaches and malware or spyware.
- Fake shopping websites and payment pages.
- Account takeover and password reuse.
- SIM-swap fraud.
- Social engineering.
- Lost or stolen cards and contactless-payment misuse.
- Carding and criminal use of stolen card details.
- Warning signs, preventive measures, reporting steps, and technology used to reduce fraud.
It includes guidance for cardholders, banks and financial institutions, and merchants, as well as the steps to take after an unauthorized transaction. The document is for cybersecurity education and recognition rather than instructions for committing fraud.
## Cipher and steganography distinction
- **Substitution ciphers** replace or transform characters according to a rule or key.
- **Transposition ciphers** preserve the original characters but rearrange their positions.
- **Steganography** hides the existence of a message by modifying content in a carrier file.
- **Encryption** transforms plaintext so it cannot be read without the key, but it does not necessarily hide the fact that protected communication occurred.
## Disclaimer
The Python programs and notebook are educational implementations of classical cryptographic and steganographic concepts. They do not provide modern cryptographic security and should not be used to protect sensitive real-world information.

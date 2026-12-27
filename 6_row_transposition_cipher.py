def encrypt(text, key):
    text = text.replace(" ", "").upper()

    cols = len(key)
    rows = (len(text) + cols - 1) // cols

    text += 'X' * (rows * cols - len(text))

    matrix = []

    for i in range(rows):
        matrix.append(list(text[i*cols:(i+1)*cols]))

    result = ""

    for col in sorted(range(cols), key=lambda x: key[x]):
        for row in range(rows):
            result += matrix[row][col]

    return result

text = input("Enter plaintext: ")
key = [int(x) for x in input("Enter key (e.g. 3 1 2): ").split()]

print("Encrypted:", encrypt(text, key))
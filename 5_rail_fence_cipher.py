def encrypt(text, key):
    rail = [['\n' for i in range(len(text))]
            for j in range(key)]

    row = 0
    direction = 1

    for col in range(len(text)):
        rail[row][col] = text[col]

        if row == 0:
            direction = 1
        elif row == key - 1:
            direction = -1

        row += direction

    result = ""

    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result += rail[i][j]

    return result

text = input("Enter plaintext: ")
key = int(input("Enter number of rails: "))

print("Encrypted:", encrypt(text, key))
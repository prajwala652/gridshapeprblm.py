# Pattern 1 (Numbers)
print("Number Pattern:")
for i in range(1, 4):          # Rows
    for j in range(3):         # Columns
        print(i + j, end=" ")
    print()


# Pattern 2 (Alphabets)
print("\nAlphabet Pattern:")
start = ord('a')               # ASCII value of 'a'

for i in range(3):             # Rows
    for j in range(3):         # Columns
        print(chr(start + i + j), end=" ")
    print()
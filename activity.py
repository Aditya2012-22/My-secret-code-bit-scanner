print("====================================")
print("     MY SECRET CODE BIT SCANNER")
print("====================================")

# Input
secret_code = int(input("Enter Secret Code: "))
access_key = int(input("Enter Access Key: "))

print("\nBitwise Operations")
print("AND :", secret_code & access_key)
print("OR  :", secret_code | access_key)
print("XOR :", secret_code ^ access_key)

print("\nFlip Secret Code")
print("Flipped Value:", ~secret_code)

print("\nShift Operations")
print("Left Shift (1):", secret_code << 1)
print("Right Shift (1):", secret_code >> 1)

count = secret_code.bit_count()
print("\nNumber of Set Bits:", count)

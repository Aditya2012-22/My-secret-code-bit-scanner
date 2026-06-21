print("=== My Secret Code Bit Scanner ===")

secret_code = int(input("Enter Secret Code: "))
access_key = int(input("Enter Access Key: "))

if secret_code ^ access_key == 0:
    print("\nCodes Match!")
else:
    print("\nCodes Do Not Match!")

count = 0
n = secret_code

while n > 0:
    count += n & 1
    n = n >> 1

print("\nNumber of Set Bits in Secret Code:", count)
import random

msg = input("Enter your message: ")

# Convert message to binary
binary = ""
for ch in msg:
    binary += format(ord(ch), "08b")

print("\nBinary:", binary)

# Even parity
ones = binary.count("1")
if ones % 2 == 0:
    parity = 0
else:
    parity = 1

print("Parity Bit:", parity)

# Simple checksum
checksum = 0
for ch in msg:
    checksum += ord(ch)

print("Checksum:", checksum)

# Flip one random bit
bits = list(binary)
pos = random.randint(0, len(bits) - 1)

if bits[pos] == "0":
    bits[pos] = "1"
else:
    bits[pos] = "0"

received = "".join(bits)

print("\nBit flipped at position:", pos)
print("Received Binary:", received)

# Parity check
newParity = received.count("1") % 2

if newParity == parity:
    print("Parity Check: OK")
else:
    print("Parity Check: ERROR DETECTED")

# Convert received binary back to text
text = ""
for i in range(0, len(received), 8):
    byte = received[i:i+8]
    text += chr(int(byte, 2))

# Checksum check
newChecksum = 0
for ch in text:
    newChecksum += ord(ch)

if newChecksum == checksum:
    print("Checksum Check: OK")
else:
    print("Checksum Check: ERROR DETECTED")

print("Received Message:", text)

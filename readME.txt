Error Detection and Correction

Objective

This project demonstrates two simple techniques used for detecting transmission errors.
 1. Parity Bit

A parity bit is an extra bit added to the transmitted data.

- Even parity ensures the total number of 1s is even.
- If a bit changes during transmission, the parity becomes incorrect and an error is detected.

 2. Checksum

A checksum is calculated by adding the ASCII values of every character in the message.

The receiver calculates the checksum again.

If both values are equal, the message is assumed to be correct.

If not, an error is detected.

Observation

Both parity and checksum successfully detected the randomly introduced single-bit errors.

Parity is simple and fast but cannot detect every possible error.

Checksum is more reliable for larger messages and is widely used in networking.

Files

- error_detection.py
- README.md

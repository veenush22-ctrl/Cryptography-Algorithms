from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Generate a 16-byte secret key
key = get_random_bytes(16)

# Create AES cipher object
cipher = AES.new(key, AES.MODE_EAX)

# Data to encrypt
data = b"CODTECH Cyber Security Internship"

# Encrypt the data
ciphertext, tag = cipher.encrypt_and_digest(data)

print("Encrypted Data:", ciphertext)

# Decryption
cipher_dec = AES.new(key, AES.MODE_EAX, nonce=cipher.nonce)
decrypted_data = cipher_dec.decrypt(ciphertext)

print("Decrypted Data:", decrypted_data.decode())

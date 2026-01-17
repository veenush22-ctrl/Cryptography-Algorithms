from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA key pair
key = RSA.generate(2048)

private_key = key
public_key = key.publickey()

# Message
message = b"Secure Message using RSA"

# Encrypt using public key
cipher = PKCS1_OAEP.new(public_key)
encrypted_message = cipher.encrypt(message)

print("Encrypted Message:", encrypted_message)

# Decrypt using private key
cipher_dec = PKCS1_OAEP.new(private_key)
decrypted_message = cipher_dec.decrypt(encrypted_message)

print("Decrypted Message:", decrypted_message.decode())

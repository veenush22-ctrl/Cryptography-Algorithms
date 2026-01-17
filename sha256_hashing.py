import hashlib

text = "password123"

# Create SHA-256 hash
hash_value = hashlib.sha256(text.encode()).hexdigest()

print("Original Text:", text)
print("SHA-256 Hash:", hash_value)

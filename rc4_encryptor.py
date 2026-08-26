#!/usr/bin/env python3
# RC4 File Encryptor

def rc4_initialize(key):
    """Initialize RC4 S-box with our key"""
    S = list(range(256))
    j = 0
    key_length = len(key)
    
    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]
    
    return S

def rc4_generate_keystream(S, length):
    """Generate RC4 keystream"""
    keystream = []
    i = 0
    j = 0
    
    for _ in range(length):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        K = S[(S[i] + S[j]) % 256]
        keystream.append(K)
    
    return keystream

def rc4_encrypt(data, key):
    """Encrypt data using RC4"""
    if isinstance(key, str):
        key = key.encode('utf-8')
    
    S = rc4_initialize(key)
    keystream = rc4_generate_keystream(S, len(data))
    encrypted = bytes([data[i] ^ keystream[i] for i in range(len(data))])
    
    return encrypted

def main():
    filename = "file.txt"
    key = "supersecretkey"
    
    print("=" * 50)
    print("RC4 FILE ENCRYPTOR")
    print("=" * 50)
    
    # Read file
    print(f"\n[1] Reading: {filename}")
    with open(filename, 'rb') as file:
        plaintext = file.read()
    
    print(f"[+] File size: {len(plaintext)} bytes")
    print(f"[+] Original content: {plaintext[:30]}...")
    
    # Encrypt
    print(f"\n[2] Encrypting with RC4...")
    ciphertext = rc4_encrypt(plaintext, key)
    
    # Write encrypted data
    print(f"\n[3] Writing encrypted data...")
    with open(filename, 'wb') as file:
        file.write(ciphertext)
    
    print(f"[+] Encryption complete!")
    print("\n" + "=" * 50)
    print("✅ file.txt is now ENCRYPTED!")
    print("=" * 50)

if __name__ == "__main__":
    main()
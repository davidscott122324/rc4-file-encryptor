#!/usr/bin/env python3
# RC4 File Decryptor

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

def rc4_decrypt(data, key):
    """Decrypt data using RC4 (same as encryption)"""
    if isinstance(key, str):
        key = key.encode('utf-8')
    
    S = rc4_initialize(key)
    keystream = rc4_generate_keystream(S, len(data))
    decrypted = bytes([data[i] ^ keystream[i] for i in range(len(data))])
    
    return decrypted

def main():
    filename = "file.txt"
    key = "supersecretkey"  # Must be the SAME key used for encryption
    
    print("=" * 50)
    print("RC4 FILE DECRYPTOR")
    print("=" * 50)
    
    # Read encrypted file
    print(f"\n[1] Reading encrypted file: {filename}")
    with open(filename, 'rb') as file:
        ciphertext = file.read()
    
    print(f"[+] File size: {len(ciphertext)} bytes")
    
    # Decrypt
    print(f"\n[2] Decrypting with RC4...")
    plaintext = rc4_decrypt(ciphertext, key)
    
    # Write decrypted data
    print(f"\n[3] Writing decrypted data...")
    with open(filename, 'wb') as file:
        file.write(plaintext)
    
    print(f"[+] Decryption complete!")
    print("\n" + "=" * 50)
    print("✅ file.txt is now DECRYPTED!")
    print("=" * 50)

if __name__ == "__main__":
    main()
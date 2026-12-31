import struct
from Crypto.Cipher import AES

KEY_SIZE = 16


def make_counter(seq):
    return struct.pack("<I12x", seq)


def encrypt(key, seq, data):
    if len(key) != KEY_SIZE:
        raise ValueError("Anahtar 16 bayt olmalı")

    cipher = AES.new(key, AES.MODE_CTR, nonce=b'', initial_value=make_counter(seq))
    return cipher.encrypt(data)


def decrypt(key, seq, data):
    return encrypt(key, seq, data)


if __name__ == "__main__":
    test_key = bytes(range(16))
    mesaj = b'\x01\x00' + bytes(14)

    sifreli = encrypt(test_key, 1, mesaj)
    print("Düz:    ", mesaj.hex(' '))
    print("Şifreli:", sifreli.hex(' '))
    print("Çözülen:", decrypt(test_key, 1, sifreli).hex(' '))
    print("seq=2:  ", encrypt(test_key, 2, mesaj).hex(' '))

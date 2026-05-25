import hmac
import hashlib
import AES_generator

HMAC_SIZE = 32

class HMAC:

    @staticmethod
    def pack(plaintext, key):
        ciphertext = AES_generator.encrypt_aes(plaintext, key)
        signature = hmac.new(key, ciphertext, hashlib.sha256).digest()

        return signature + ciphertext
    
    @staticmethod
    def unpack(package, key):
        
        recv_hmac = package[:HMAC_SIZE]
        ciphertext = package[HMAC_SIZE:]

        expected = hmac.new(key, ciphertext, hashlib.sha256).digest()

        if hmac.compare_digest(expected, recv_hmac):
            decrypt = AES_generator.decrypt_aes(ciphertext, key)
            return decrypt, None
        else: 
            return None, "HMAC Verification Failed! (Data tampered)"
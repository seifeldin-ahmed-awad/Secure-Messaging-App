import random
import math
from Crypto.Util.number import getPrime


class RSA_generator:

    @staticmethod
    def generate_prime_number():
        return getPrime(512)


    @staticmethod
    def generate_keys():
        p = RSA_generator.generate_prime_number()
        q = RSA_generator.generate_prime_number()
        n = p * q

        num = (p-1) * (q-1)
        e = 0

        found_gcd = False

        while not found_gcd:
            e = random.randint(2, n - 1)
            if  math.gcd(e, num) == 1:
                found_gcd = True

        d = pow(e, -1, num)

        public_key = (e, n)
        private_key = (d, n)

        return public_key, private_key


    @staticmethod
    def RSA_encrypt(message, e, n):
        mess = int.from_bytes(message,'big')
        cipher = pow(mess, e, n)

        return cipher

    @staticmethod
    def RSA_decrypt(cipher, num, n):
        mess_int = pow(cipher, num, n)

        message_bytes = mess_int.to_bytes((mess_int.bit_length() + 7) // 8, 'big')
        message_bytes = message_bytes.zfill(16)
        return message_bytes[-16:]
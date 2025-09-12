import random
import sympy

def generate_prime(bits):
    while True:
        prime_candidate = random.getrandbits(bits)
        if sympy.isprime(prime_candidate):
            return prime_candidate

def generate_keys(p, g):
    a = random.randint(2, p - 1)  # Private key for Alice
    print('\n1A) Alice gera uma chave privada randomica:', a)
    b = random.randint(2, p - 1)  # Private key for Bob
    print('1B) Bob gera uma chave privada randomica:', b)

    A = pow(g, a, p)  # Public key for Alice
    print(f'\n2A) Alice calcula sua chave publica A = g**a % p e envia para Bob. A =', A)
    B = pow(g, b, p)  # Public key for Bob
    print(f'2B) Bob calcula sua chave publica B = g**b % p e envia para Alice. B =', B)

    shared_secret_A = pow(B, a, p)  # Shared secret for Alice
    print(f'\n3A) Segredo calculado localmente por Alice: B**a % p. Segredo_Alice=', shared_secret_A)
    shared_secret_B = pow(A, b, p)  # Shared secret for Bob
    print(f'3B) Segredo calculado localmente por Bob: A**b % p. Segredo_Bob', shared_secret_A)

    # Both shared secrets should be the same
    assert shared_secret_A == shared_secret_B

    return shared_secret_A

def main():
    # Public parameters (these values could be agreed upon in advance)
    bits = 64  # Number of bits for the prime number
    p = generate_prime(bits)
    g = 5   # Generator

    shared_secret = generate_keys(p, g)
    print("\nChave secreta compartilhada em Hexa:", hex(shared_secret))
    print("Chave secreta compartilhada em Decimal:", shared_secret)

if __name__ == "__main__":
    main()

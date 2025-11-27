import itertools

target = input("Please enter your password:")

def mock_login(password):
    return password == target


def brute_force_attack(characters, max_length):
    if any(ch not in characters for ch in target):
        print("Password contains invalid characters!")
        return

    print("starting brute force attack...")
    attempts = 0

    for length in range(1, max_length + 1):
        for combination in itertools.product(characters, repeat=length):
            attempts += 1
            guess = ''.join(combination)
            if mock_login(guess):
                print(f"Password found: {guess}")
                print(f"Attempts made: {attempts}")
                return
            if attempts % 1 == 0:
                print(f"Attempts so far: {attempts}")
            if any(ch not in characters for ch in guess):
                print("Password contains invalid characters!")
        print("password not found within given parameters.")


def main():
    characters = "qwertyuiopasdfghjklzxcvbnm1234567890!@#$%^&*()[]{}?/<>"
    max_length = 1000000000000
    brute_force_attack(characters, max_length)


if __name__ == "__main__":
    main()

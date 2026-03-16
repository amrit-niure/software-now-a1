# Group Name: DAN/EXT 35
# Group Members: 
#  1: Amrit Niure (s396426)
#  2: Dipesh Wagle (s394745)
#  3: Avash Aryal (s396741)
#  4: Prabesh Shrestha (s396742)

def is_prime(number):
    """Return True if number is prime, otherwise False."""
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            return False
    return True


def main():
    """Find primes up to a user-provided limit and show summary statistics."""
    try:
        limit = int(input("Enter a limit (maximum 100): "))
    except ValueError:
        print("Invalid input. Please enter an integer number.")
        return

    if limit < 2:
        print("No prime numbers found in this range.")
        return

    if limit > 100:
        print("Limit exceeded. Setting limit to 100.")
        limit = 100

    primes = [value for value in range(2, limit + 1) if is_prime(value)]

    if not primes:
        print("No prime numbers found in this range.")
        return

    print(f"Prime numbers found: {' '.join(map(str, primes))}")
    print(f"Total primes found: {len(primes)}")
    print(f"Largest prime: {max(primes)}")
    print(f"Smallest prime: {min(primes)}")
    print(f"Sum of all primes: {sum(primes)}")


if __name__ == "__main__":
    main()
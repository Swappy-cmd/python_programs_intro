n = 100#int(input("Enter the number: "))

# Check for divisibility by 2
while n % 2 == 0:
    #maxPrime = 2
    n //= 2  # Integer division
    print(n)

# Check for odd factors from 3 to sqrt(n)
for i in range(3, int(n**0.5) + 1, 2):
    while n % i == 0:
        #maxPrime = i
        n //= i  # Integer division

# If n becomes a prime number greater than 2
if n > 2:
    maxPrime = n

print("Largest prime factor:", int(maxPrime))

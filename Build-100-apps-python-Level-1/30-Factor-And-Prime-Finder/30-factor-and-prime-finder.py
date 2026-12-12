print("=== Factor and Prime Finder ===")

number=input("Enter a number from 2 to 500 : ")
number=int(number)

if number<2 or number>500:
    print("Invalid! Please enter a number from 2 to 500.")
else:
    factors=[]
    for divisor in range(1,number+1):
        if number%divisor==0:
            factors.append(divisor)

    print()
    print("Factors of",number,":",factors)
    print("Number of factors :",len(factors))

    if len(factors)==2:
        print(number,"is a PRIME number. Only 1 and itself can divide it.")
    else:
        print(number,"is NOT a prime number. It is a COMPOSITE number.")

    primes=[]
    for candidate in range(2,number+1):
        is_prime=True
        for divisor in range(2,candidate):
            if candidate%divisor==0:
                is_prime=False
        if is_prime==True:
            primes.append(candidate)

    print()
    print("All prime numbers from 2 to",number,":")
    print(primes)
    print("That is",len(primes),"prime numbers.")

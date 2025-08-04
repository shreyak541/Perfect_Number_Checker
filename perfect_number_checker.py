def factor(number):
    fact = []
    for i in range (1,number):
        if number % i == 0:
            fact.append(i)
    return fact

def perfect_number_checker(fact,number):
    total = sum(fact)
    if total == number:
        return ("It's a Perfect Number!")
    else:
        return("It's not a Perfect Number")




print("                    Perfect Number Checker                   ")
print("------------------------------------------------------------")

number = int(input("\nEnter a number: "))
fact = factor(number)
print("Proper divisors:", fact)
print("Sum of divisors:", sum(fact))
print(perfect_number_checker(fact,number))

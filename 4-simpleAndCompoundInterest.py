Principle = int(input("Enter the principal amount: "))
Rate = float(input("Enter the rate of interest (in %): "))
Time = int(input("Enter the time period (in years): "))
SimpleInterest = (Principle * Rate * Time) / 100
print(f"The simple interest for a principal amount of {Principle} at  a rate of {Rate}% over {Time} years is: {SimpleInterest}")
CompoundInterest = Principle * (1 + Rate /100) ** Time - Principle
print(f"The compound interest for a principal amount of {Principle} at a rate of {Rate}% over {Time} years is: {CompoundInterest}")
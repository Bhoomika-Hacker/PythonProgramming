Name = input("Enter your name: ")
Age = int(input("Enter your age: "))
salary = float(input("Enter your salary: "))
Total_Working_Experience = int(input("Enter your total working experience in years: "))
credit_Score = int(input("Enter your credit score: "))
EMI = float(input("Enter your existing monthly EMI: "))

if (Age >= 21 and Age <= 58 and salary >= 25000 and Total_Working_Experience >= 2 and credit_Score >= 650 and
    EMI <= salary * 0.4):

    print(f"\nCongratulations {Name}, you are eligible for the loan.")

    if salary >= 100000:
        print("Maximum Loan Eligibility: ₹15,00,000")

    elif salary >= 60000:
        print("Maximum Loan Eligibility: ₹10,00,000")

    elif salary >= 40000:
        print("Maximum Loan Eligibility: ₹5,00,000")

    else:
        print("Maximum Loan Eligibility: ₹2,00,000")

else:
    print(f"\nSorry {Name}, you are not eligible for the loan.")
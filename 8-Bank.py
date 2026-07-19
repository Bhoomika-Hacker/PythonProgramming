# Employee Loan Eligibility System

age = int(input("Enter Age: "))
salary = int(input("Enter Monthly Salary: "))
experience = int(input("Enter Experience (Years): "))
credit = int(input("Enter Credit Score: "))
emi = int(input("Enter Existing EMI: "))

if age < 21 or age > 58:
    print("Rejected: Invalid Age")

elif experience < 2:
    print("Rejected: Experience should be at least 2 years")

elif credit < 650:
    print("Rejected: Credit Score is too low")

elif emi > salary * 0.4:
    print("Rejected: EMI is more than 40% of Salary")

elif salary >= 100000:
    print("Eligible for Loan: ₹15,00,000")

elif salary >= 60000:
    print("Eligible for Loan: ₹10,00,000")

elif salary >= 40000:
    print("Eligible for Loan: ₹5,00,000")

elif salary >= 25000:
    print("Eligible for Loan: ₹2,00,000")

else:
    print("Rejected: Salary is less than ₹25,000")
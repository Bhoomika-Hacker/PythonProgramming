# Loan Approval Engine

# Loan Approval Engine

name = input("Enter your name: ")
designation = input("Enter your designation: ")
salary = float(input("Enter monthly salary (₹): "))
credit_score = int(input("Enter credit score: "))
existing_loan = float(input("Enter existing loan amount (₹): "))
employment_type = input("Enter employment type (Permanent/Contract): ").lower()

print("\n----------- Loan Application Details -----------")
print("Applicant Name :", name)
print("Designation    :", designation)
print("Monthly Salary : ₹", salary)
print("Credit Score   :", credit_score)
print("Employment Type:", employment_type.title())

if salary > 80000 and credit_score > 750 and existing_loan < 20000 and employment_type == "permanent":
    print("\nLoan Status: Approved Immediately")
    print("Congratulations,", name + "!")
    print("Based on your excellent financial profile and stable employment,")
    print("your loan has been approved without any additional verification.")

elif salary > 50000 and credit_score >= 650 and employment_type == "permanent":
    print("\nLoan Status: Approved with Caution")
    print("Dear", name + ",")
    print("Your loan application has been approved.")
    print("However, a few additional verification checks will be completed before disbursement.")

elif credit_score < 600:
    print("\nLoan Status: Rejected")
    print("Dear", name + ",")
    print("We regret to inform you that your loan application has been rejected.")
    print("Reason: Your credit score is below the minimum eligibility requirement (600).")
    print("We recommend improving your credit score by paying EMIs on time")
    print("and reducing outstanding debts before applying again.")

elif employment_type == "contract" and salary < 50000:
    print("\nLoan Status: Rejected")
    print("Dear", name + ",")
    print("Your application has been rejected because")
    print("contract employees earning below ₹50,000 are not eligible")
    print("for automatic loan approval under the current policy.")

elif existing_loan > 100000:
    print("\nLoan Status: Rejected")
    print("Dear", name + ",")
    print("Your existing loan amount is very high.")
    print("Please reduce your outstanding loan balance before reapplying.")

else:
    print("\nLoan Status: Manual Review Required")
    print("Dear", name + ",")
    print("Your application does not meet the automatic approval or rejection criteria.")
    print("It has been forwarded to the loan verification team for manual review.")
    print("You will be notified after the verification process is completed.")

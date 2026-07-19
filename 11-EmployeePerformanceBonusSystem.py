# Employee Performance Bonus System

rating = int(input("Enter employee rating (1-5): "))
experience = int(input("Enter years of experience: "))
project_status = input("Enter project delivery status (on time/delayed): ").lower()

if rating == 5 and experience > 10 and project_status == "on time":
    bonus = 30
elif rating == 4 and experience > 7:
    bonus = 20
elif rating == 3 and project_status == "delayed":
    bonus = 5
else:
    bonus = 0

print("Employee Bonus:", bonus, "%")
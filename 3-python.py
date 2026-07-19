SDP = int(input("Enter the marks of SDP:"))
LLM = int(input("Enter the marks of LLM:"))
ML = int(input("Enter the marks of ML:"))
OOPS = int(input("Enter the marks of OOPS:"))
Python = int(input("Enter the marks of Python:"))
Java = int(input("Enter the marks of Java:"))
sql = int(input("Enter the marks of SQL:"))
sum = SDP + LLM + ML + OOPS + Python + Java + sql
print("The sum of the marks is:", sum)
length = len([SDP, LLM, ML, OOPS, Python, Java, sql])
print("The number of subjects is:", length)
avg = sum / length
print("The average of the marks is:", avg)

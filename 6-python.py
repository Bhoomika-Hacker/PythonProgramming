# Write a program to check whether a letter is a vowel in uppercase or lowercase
alphabet = input("Enter an alphabet: ").strip().lower()

if len(alphabet) != 1 or not alphabet.isalpha():
    print("Please enter only one alphabet.")
elif alphabet in "aeiou":
    print("The alphabet is a vowel.")
else:
    print("The alphabet is a consonant.")

str = input("Enter an alphabet: ").strip().lower()
if(str == 'a' or str == 'e' or str == 'i' or str == 'o' or str == 'u'):
    print("The alphabet is a vowel.")
else:
    print("The alphabet is a consonant.")
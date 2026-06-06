import random
import string
print("---Password Generator---")
Length=int(input("Enter Length of the password:"))
characters=string.ascii_letters+string.digits+string.punctuation
password=""
for i in range(Length):
    password+=random.choice(characters)
print("Generated password:",password)

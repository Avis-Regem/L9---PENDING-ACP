user_input = input("Enter a character: ")

if len(user_input) == 1 and user_input.isalpha():
    print("It is a alphabet.")
else:
    print("It is NOT a alphabet.")
#Function to check the password
def check_password(password):

    #Check if password length is between 8 and 35
    if len(password) >= 8 and len(password) <= 35:
        length = True
    else:
        length = False

    #Check if password has an uppercase letter
    uppercase = False #assuming there is no uppercase letter

    for char in password:
        if char.isupper():
            uppercase = True
            break #once uppercase letter is found no need to continue loop

    #Check if password has a lowercase letter
    lowercase = False #assuming there is no lowercase letter

    for char in password:
        if char.islower():
            lowercase = True
            break #once lowercase letter is found no need to continue loop

    #Check if password has a digit
    digit = False #assuming no digit is present

    for char in password:
        if char.isdigit():
            digit = True
            break #once digit is found no need to continue loop

    #Check if password has a special character
    special = False #assuming there is no special character

    for char in password:
        if not char.isalnum() and not char.isspace(): #checks for special character by making sure it is not alphanumeric and not a space
            special = True
            break #once special character is found no need to continue loop

    #Check if password contains a space
    if " " not in password:
        nospaces = True #no spaces present
    else:
        nospaces = False #space is present

    # Display the results
    print("\nPassword Criteria Checklist:")

    if length:
        print("Length: ☑️")
    else:
        print("Length: ❌ Password isn't between 8 and 35 characters")

    if uppercase:
        print("Uppercase: ☑️")
    else:
        print("Uppercase: ❌ Password doesn't contain an uppercase letter")

    if lowercase:
        print("Lowercase: ☑️")
    else:
        print("Lowercase: ❌ Password doesn't contain a lowercase letter")

    if digit:
        print("Digit: ☑️")
    else:
        print("Digit: ❌ Password doesn't contain a digit")

    if special:
        print("Special character: ☑️")
    else:
        print("Special character: ❌ Password doesn't contain a special character")

    if nospaces:
        print("No spaces: ☑️")
    else:
        print("No spaces: ❌ Password contains a space character")

    # Count how many criteria are satisfied
    score = 0 #inital score 0

    if length:
        score += 1 #increment score if length criterion is met

    if uppercase:
        score += 1 #increment score if uppercase criterion is met

    if lowercase:
        score += 1 #increment score if lowercase criterion is met

    if digit:
        score += 1 #increment score if digit criterion is met   

    if special:
        score += 1 #increment score if special character criterion is met

    if nospaces:
        score += 1 #increment score if no spaces criterion is met

    # Decide the overall strength
    if score == 6:
        print("\nPassword Strength: Strong.")
        return True  #tells the loop that all criteria are met

    elif score >= 4:
        print("\nPassword Strength: Moderate, password could be stronger.")
        return True  #password is ok but not strong

    else:
        print("\nPassword Strength: Weak. Please try again.")
        return False  #password needs to be entered again


#Keep asking for password until all criteria are met
while True:

    #Ask the user to enter password
    password = input("\nEnter your password: ")

    #Send the password to the function
    result = check_password(password)

    #If all 6 criteria are satisfied
    if result == True:
        print("\nPassword accepted!")
        print("Thank you for using the Password Strength Analyzer.")
        break  #stop the loop

    #If one or more criteria are not satisfied
    else:
        print("\nOops! Please enter the password again.")
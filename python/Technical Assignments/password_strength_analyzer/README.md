The program creates a function called check_password. This function is used to check whether the password follows all the given rules.

The program first checks the length of the password. It makes sure that the password has at least 8 characters and at most 35 characters. If the length is correct, it is marked as True. Otherwise, it is marked as False.

Next, the program checks for an uppercase letter. It goes through the password character by character. If it finds an uppercase letter, the condition becomes True and the loop stops.

Then, the program checks for a lowercase letter. It checks each character and changes the condition to True when it finds a lowercase letter.

After that, the program checks for a digit. It goes through each character and checks whether it is a number. If a number is found, the condition becomes True.

The program then checks for a special character. A special character is a character that is not a letter, number, or space. For example, @, #, $, and ! can be special characters.

Next, the program checks for spaces. It makes sure that the password does not contain any space. If there is no space, the condition is True.

After checking all the criteria, the program displays a checklist. It shows which requirements are satisfied and which requirements are not satisfied.

The program then calculates a score. Every satisfied criterion gives 1 point. Since there are 6 criteria, the maximum score is 6.

If the score is 6, the password is considered Strong and is accepted.

If the score is 4 or 5, the password is considered Moderate, is accepted but it can be better.

If the score is below 4, the password is considered Weak and is not accepted which means user has to enter a better password.

The function returns True when all 6 criteria are satisfied. Otherwise, it returns False.

The program uses a while loop to keep asking for a password until it is not weak.

If the function returns True, the loop stops and the password is accepted.

If the function returns False, the program asks the user to enter the password again.

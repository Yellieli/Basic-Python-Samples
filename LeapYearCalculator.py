def checkLeapyear(year): #Function for checking the conditions of year entered by user
    REM_YEAR = 0

    if year % 4 == REM_YEAR: #If year can be divided evenly by 4, following conditions is needed:
        if year % 400 == REM_YEAR: #If year can be divided evenly by 400, return a true
            return True
        elif year % 100 == REM_YEAR:
            return False
        else:
            return True #If year can be duvided evenly by 100 or other numbers, return a false
    elif year % 4 > REM_YEAR: #If conditions didn't met return false
        return False
    
def main(): #Main function
    yearNum = None
    while True: #While loop to end the infinite iteration
        
        inputYear = input('Year: ')
        if inputYear.lower() == 'done': #Conditional statement for supporting the while statement
            print('*****Thank you for using the program!*****')
            break
        try: #try except to check the input
            yearNum = int(inputYear)
            if yearNum > 1582: #If statement to check if the number entered is in gregorian calendar
                print('Is', inputYear, 'a leap year? ', checkLeapyear(yearNum))
                continue
            else: #error statement for numbers that aren't in the gregorian calendar
                print('The year must be greater than 1582, the first year the Gregorean calendar was employed.')
                continue
        except ValueError: #Error statement for non-numerical input
            print('Invalid input! please enter a valid year...')
            continue
print('*****LEAP YEAR CALCULATOR*****')
main() #printing the main function
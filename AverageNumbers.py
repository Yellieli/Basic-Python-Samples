def aveCalculation(sum, count): #Definition of function for the calculation of average of numbers
    return sum/count

def main(): #main function
    sumOfNum = 0
    count = 0
    while True:
        inputNum = input('Enter a Number: ')
        
        if inputNum.lower() == 'done': #if statement to check user's input
            if count > 0:
                print('Sum: ', sumOfNum)
                print('Count: ', count)
                print('Average:', aveCalculation(sumOfNum, count)) #calling the aveCalculation function
                break
            else:
                print('No number were entered')
            break
        try: #try catch for value error
            floatNumber = float(inputNum)
            sumOfNum =+ floatNumber
            count += 1
        except ValueError:
            print('Error! Please enter a numeric input!')
            continue
main() #Calling main function to print program
            
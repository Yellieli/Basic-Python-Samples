rep = 0
while rep < 3:
    try:
        print('before')
        mul = input('What is 59 multiplied by 6? ')
        intMul = int (mul)
    except ValueError:
        pritn('Error, Please input numeric input')
    
    rep = rep + 1
    leftRep = 4 - (rep + 1)
    print('Your answer is', mul)
    if intMul == 354:
        print('You are correct!')
        break
    else:
        print('You are wrong! You only have ', leftRep, ' attempts left...')
    print('after')
print('Thank you for using the program!')
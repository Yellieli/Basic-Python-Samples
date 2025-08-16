def computePay(h, r): #Function for computation of grosspay
        OVER_TIME = 40.0
        if numOfHours >= OVER_TIME:
            totPay = ((numOfHours - OVER_TIME) * (ratePerHour * 1.5)) + (ratePerHour * OVER_TIME) #Formula for totalPay with overtime
            return totPay
        else:
            totPay = (ratePerHour * OVER_TIME) #formula for total pay
            return totPay

try:
    hours = input('Enter Hours: ')
    numOfHours = float(hours)
    rate = input('Enter Rate: ')
    ratePerHour = float(rate)
    print('Pay: ',computePay(numOfHours, ratePerHour)) #Calling computePay function
except ValueError:
    print('Error, Please input numeric input')

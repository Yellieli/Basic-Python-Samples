def computeGrade(floatScore):  #function for computation of grade
    if floatScore >= 0.9 and floatScore <= 1.0:
        return 'A'
    elif floatScore >= 0.8 and floatScore < 0.9:
        return 'B'
    elif floatScore >= 0.7 and floatScore < 0.8:
        return 'C'
    elif floatScore >= 0.6 and floatScore < 0.7:
        return 'D'
    elif floatScore >= 0.0 and floatScore < 0.6:
        return 'F'
    else:
        return 'Bad Score'

try: #tryexcept for getting input from user
    score = input('Enter Score: ')
    floatScore = float(score)
    print(computeGrade(floatScore)) #calling computeGrade function
except ValueError:
    print('Error, Please input numeric input')
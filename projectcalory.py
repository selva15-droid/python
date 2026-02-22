print('Calory convector')
print('====== =========')
height=float(input('Enter your height:'))
weight=int(input('Enter your weight:'))
height_m = height/100
bmi = weight / (height_m * height_m)
print('Your BMI vlaue is:',round(bmi))


def daily_calorie(bmi):
    if bmi < 18.5:
        return 2200
    elif bmi < 25:
        return 2000
    else:
        return 1800
print('Your daily needed calorie is:'.daily_calorie())

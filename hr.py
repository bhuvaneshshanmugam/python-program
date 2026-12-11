a=int(input('english'))
b=int(input('social'))
c=int(input('science'))
d=int(input('maths'))
e=int(input('tamil'))
avg=(a+b+c+d+e)/5
total=(a+b+c+d+e)
if 90<=avg and avg<=100 :
    print('a grade')
elif 80<=avg and avg<=90:
    print('b grade')
elif 70<=avg and avg<=60:
    print('c grade')
elif 60<=avg and avg<=50:
    print('d grade')
elif avg<50:
    print(' u r failed ')
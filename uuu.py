a=int(input('enter the amount'))
b=int(input('enter year'))
if a>500000:
    print('annual ',a+(a*(8/100)))
    print((b*(a*(8/100)))+a)
elif 200000<=a and a<=500000:
    print('annual',a+(a*(6/100)))
    print((b*(a*(6/100)))+a)
elif 50000>=a and a>=199999:
    print('annual',a+(a*(4/100)))
    print((b*(a*(4/100)))+a)
elif a<=50000:
    print('annual',a+(a*(2/100)))
    print((b*(a*(2/100)))+a)

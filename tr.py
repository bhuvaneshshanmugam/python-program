n=int(input('enter the amount'))
if(18>n):
 print('not eligible')
elif(18<=n and n<=30):
  print('5000')
elif(31<=n and n<=45):
    print('7000')
elif(46<=n and 60>=n):
     print('10000')
elif(60<n):
    print('not eligible')

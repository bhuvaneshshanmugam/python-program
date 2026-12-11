v=[1,2,3,5,6,7]
f=len(v)+1
total= f*(f+1)//2
missing=total-sum(v)
print('missing number is:',missing)
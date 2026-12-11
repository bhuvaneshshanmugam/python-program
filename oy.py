n=int(input())
m=n
s=0
while(n>0):
    s=s+(n%10)**3
    n=n//10
if(s==m):
    print('amstrong')
else:
    print('not amstrong')
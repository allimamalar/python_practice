n=6
#1 la iterate aguthu, return n+1
for i in range(1,n+1): 
    #space kaga 5-1=4 space allocate panuthu
    space=" "*(n-i)
    #star ah 2*1-1=1 so 1st star print pannum
    star="*"*(2*i-1)
    print(space+star)
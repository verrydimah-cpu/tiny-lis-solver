# Patience sorting; bisect_left keeps it strictly increasing.
import glob,sys
from bisect import bisect_left
path=(sys.argv[1:]+glob.glob('/input/*.in'))[0]
data=list(map(int,open(path).read().split()))[::-1]
answers=[]
for _ in range(data.pop()):
    tails=[]
    for _ in range(data.pop()):
        value=data.pop()
        i=bisect_left(tails,value)
        tails[i:i+1]=[value]
    answers+=str(len(tails)),
out=path.replace('input','output').replace('.in','.out')
open(out,'w').write('\n'.join(answers))

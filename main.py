import os,re
os.chdir('/input')
p=os.listdir()[0]
open('/output/'+p[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(p).read())))))
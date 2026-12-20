import glob,re
f=glob.glob('/input/*')[0]
open(f'/output/{f[7:-2]}out','w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(f).read())))))
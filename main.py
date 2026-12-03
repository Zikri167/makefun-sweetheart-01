import re,json,os
L=lambda s:[x.lower()for x in re.findall(r'\w+',s)]
N=lambda s:[x for x in re.findall(r'\w+',s)if x[0].isupper()and x!='I']
a=os.getenv('MAKEFUN_INPUT_DIR','/input')
f,=os.listdir(a)
e,t,r,n=json.load(open(a+'/'+f)).values()
s={x for x in L(n)if x[2:]}
a=[];p=''
for x in r:
 if x>'u':
  if s&{*L(x[6:])}:a+=N(x[6:])
 else:p=x[11:]
r=' '.join([e,'vent safe quest eager yay alone heart rest'.split()['aabehlst'.find(t[0])+(t[2]>'w')]]+a)
if L(r)==L(p):r+=' a'
x=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
open(x+'/'+f[:-2]+'out','w').write(json.dumps(dict(reply=r,remember=N(n))))
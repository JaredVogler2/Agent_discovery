"""Scaled ambiguity certificates and an off-grid witness."""
import csv,numpy as np, matplotlib.pyplot as plt
rows=list(csv.DictReader(open('bounds.csv')))
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,3.8),layout='constrained')
for key,power,color,label in [('A',1/3,'#b24715','Directional contrast'),('M',2/3,'#046767','Displacement')]:
    data=[r for r in rows if r['class']=='smooth' and r['measure']==key]
    x=np.array([int(r['j']) for r in data])
    l=np.array([float(r['lower']) for r in data])
    h=np.array([float(r['upper']) for r in data])
    a.fill_between(x,l,h,color=color,alpha=.15)
    a.plot(x,h,'o-',ms=4,color=color,label=label)
    a.plot(x,l,'o-',ms=4,color=color)
    a.plot(x,np.sqrt(h[0]*l[0])*10**(-power*(x-x[0])),color=color,ls=':')
a.set(yscale='log',xticks=x,xlabel='Tolerance exponent j (ε = 10⁻ʲ)',ylabel='Certified bounds',title='Worst ambiguity from four views')
a.legend(frameon=False)
x=np.linspace(0,.5,1201)
b.plot(x,np.sin(16*np.pi*x),color='#046767')
z=np.arange(5)/8
b.scatter(z,z*0,color='#b24715',s=35,label='Lattice samples',zorder=5)
b.set(xticks=z,xlabel='First coordinate',ylabel='First displacement / amplitude',title='Periodic error missed by the lattice',ylim=(-1.35,1.6))
b.legend(frameon=False,loc='upper right')
for ax in (a,b):ax.spines[['top','right']].set_visible(False)
fig.savefig('ambiguity.png',dpi=160)

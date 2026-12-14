"""Run with Python 3, NumPy, Matplotlib and SciPy. No experimental files required."""
from math import exp,log
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import csv
navy,green,rust,slate='#162E45','#00776F','#B54421','#526578'
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':slate,'xtick.color':slate,'ytick.color':slate,'text.color':navy,'xtick.major.size':0,'ytick.major.size':0,'pdf.fonttype':42})
def grid(ax):
    ax.grid(axis='y',color='#d9e3e6',lw=.65)
    ax.set_axisbelow(True)
fig, ax=plt.subplots(figsize=(6.5,2.45))
grid(ax)
ax.set(xlim=(.1,15.2),ylim=(30,101),xticks=[1,4,7,14],yticks=[30,45,60,75,90],ylabel='ABR threshold (dB SPL)',xlabel='Days after withdrawal')
ax.axhline(90,c=slate,ls=':',lw=1)
ax.text(10.5,93,'Upper test level',ha='center',color=slate)
ax.plot([1,7],[40,90],ls='--',c=rust,lw=1.55)
ax.scatter(4,65,s=38,color=rust)
ax.text(4.32,62,'65 dB minimum*',color=rust)
ax.vlines([1,4],[40,40],[45,55],color=green,lw=6)
ax.scatter([7,14],[90,90],color=green,s=46,zorder=3)
ax.text(7,81,'~90',ha='center',color=green)
ax.text(14,81,'~90',ha='center',color=green)
ax.text(1,33,'40–45',ha='center',color=green)
ax.text(4,33,'40–55',ha='center',color=green)
fig.tight_layout(pad=.35)
fig.savefig('withdrawal.pdf')
# Toy model in dimensionless time. u is normalized drive, D is deficit.
a,b,T,E,c=1.,2.,4.,1.,.5
def step(d,u,h):
    k=a+b*u
    q=b*u/k
    return q+(d-q)*exp(-k*h)
def reach(z):
    return -log(1-z*(a+b)/b)/(a+b)
def hold(z):
    return a*z/(b*(1-z))
def budget(z):
    h=reach(z)
    return h+(T-h)*hold(z)
z=brentq(lambda z:budget(z)-E,0,step(0,1,E))
h=reach(z)
paths={'Early':[(E,1),(T-E,0)],'Late':[(T-E,0),(E,1)],'Uniform':[(T,E/T)],'Lowest peak':[(h,1),(T-h,hold(z))]}
fig,axes=plt.subplots(1,2,figsize=(6.5,2.45))
with open('trajectories.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['history','time','drive_on_segment','deficit'])
    for (name,segments),col,style in zip(paths.items(),[rust,navy,slate,green],['-','-','--','-.']):
        assert abs(sum(dt*u for dt,u in segments)-E)<1e-10
        t=d=peak=0
        for i,(dt,u) in enumerate(segments):
            ts=np.linspace(0,dt,201)
            ds=[step(d,u,s) for s in ts]
            check=solve_ivp(lambda s,y:b*u-(a+b*u)*y,[0,dt],[d],rtol=1e-11,atol=1e-13,t_eval=ts)
            assert np.max(abs(check.y[0]-ds))<1e-9
            for s,x in zip(ts,ds): w.writerow((name,t+s,u,x))
            ax=axes[0 if name in ('Early','Late') else 1]
            ax.plot(t+ts,ds,color=col,lw=1.9,ls=style,label=None if i else name)
            t+=dt
            d=ds[-1]
            peak=max(peak,d)
        print(name,'peak',peak,'end',d)
        if name=='Lowest peak':assert abs(peak-z)<1e-10
print('budget at c',budget(c),'time to cap',reach(c),'optimal time,drive',h,hold(z))
for j,ax in enumerate(axes):
    grid(ax)
    ax.set(xlim=(0,T),ylim=(0,.72),xticks=range(5),yticks=[0,.2,.4,.6],xlabel='Model time')
    ax.legend(loc='lower left',bbox_to_anchor=(0,1),ncol=2,frameon=False,handlelength=1.5,columnspacing=.9)
    ax.axhline(.5,ls=':',lw=1.1,color=slate)
    ax.text(2,.525,'cutoff',ha='center',color=slate,fontsize=8)
axes[0].set_ylabel('Deficit D')
fig.tight_layout(pad=.4)
fig.savefig('histories.pdf')
# Additional independent check of endpoint and minimum-peak bounds.
rng=np.random.default_rng(11)
for _ in range(1000):
    us=rng.dirichlet(np.ones(16))*4
    if max(us)>1:continue
    d=p=0
    for u in us:
        d=step(d,u,.25)
        p=max(p,d)
    assert step(0,1,E)*exp(-a*(T-E))-1e-10<=d<=step(0,1,E)+1e-10
    assert p>=z-1e-10

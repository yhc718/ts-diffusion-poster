"""Rebuild the vector figures from the experiment summaries. No model inference."""
from pathlib import Path
import json, subprocess
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt, font_manager as fm
from matplotlib.patches import Rectangle
base=Path(__file__).resolve().parent
out=base/'figures'
out.mkdir(exist_ok=True)
def data(name): return json.loads((base/'data'/(name+'.json')).read_text())
try:
    for weight in ['Regular','SemiBold','Light']:
        fm.fontManager.addfont(subprocess.check_output(['kpsewhich','IBMPlexSans-'+weight+'.otf'],text=True).strip())
except (OSError,subprocess.CalledProcessError): pass
mpl.rcParams.update({'font.family':'sans-serif','font.sans-serif':['IBM Plex Sans','DejaVu Sans'],'pdf.fonttype':42,'axes.linewidth':.8,'axes.edgecolor':'#AAAAAA','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'font.size':16,'xtick.color':'#555555','ytick.color':'#555555','xtick.major.size':0,'ytick.major.size':0})
B='#1F4FD1'; G='#666666'; L='#e1e3e8'; K='#111111'; MID='#9cabbf'
def save(fig,name):
    fig.savefig(out/(name+'.pdf'),transparent=True)
    plt.close(fig)
# Conceptual figure in the style of the original poster.
# Grey: an illustrative learned density, dashed: a more concentrated distribution.
# The blue line is a normalized power of the same density.
x=np.linspace(-3.9,5.8,3500)
def norm(y):return y/(y.sum()*(x[1]-x[0]))
def bump(center,width):
    t=(x-center)/width
    return np.exp(-.5*t*t)
p=norm(.92*bump(-.86,.56)+.08*bump(3.15,.48))
sharp=norm(p**2.9); ts=norm(p**.24)
fig=plt.figure(figsize=(9.8,4.05))
a=fig.add_axes([.012,.134,.976,.85]);a.axis('off');a.set_xlim(x.min(),x.max());a.set_ylim(0,1.28)
a.fill_between(x,p,color='#dedfe1',lw=0)
a.plot(x,sharp,color='#74767c',lw=2.65,ls=(0,(6,4)))
a.plot(x,ts,c=B,lw=3.6)
a.axhline(0,c='black',lw=2.3)
a.text(-.34,1.12,'Concentrated sampling',color=K,fontsize=19,va='center')
a.text(-1.48,.55,'Data',ha='right',fontsize=19)
a.text(-2.12,.195,'Tempered\nsampling',ha='right',color=B,fontsize=20,linespacing=1.0)
a.text(3.15,ts[x>1.4].max()+.07,'Rare but valid',fontsize=19,ha='center')
a.text(x.max(),-.05,'Outcomes',ha='right',fontsize=18,va='top')
save(fig,'support')
# Both result panels use only the Poster-TS values.
s=data('nuplan_sweep'); assert s['N']==50 and s['K']==16
r=s['summary']; aa=np.array([0.,.3,.5,.7,1.,1.3])
fig=plt.figure(figsize=(9.0,4.48))
for i,(key,title,limit,ticks,fac,fmt) in enumerate([('ego_pairwise_fde','Endpoint diversity (m)',4.51,[0,2,4],1,'.2f'),('ego_miss_rate_2m','Miss rate (%)',51,[0,20,40],100,'.0f')]):
    y=np.array([r[f'ts_a{v:.1f}_x0'][key]*fac for v in aa])
    a=fig.add_axes([.064+i*.52,.225,.394,.61])
    a.set_xlim(-.05,1.5);a.set_ylim(0,limit)
    a.set_yticks(ticks);a.set_xticks([0,.5,1,1.3],['0','0.5','1','1.3'])
    a.tick_params(labelsize=17.5,pad=5,colors='black');a.spines['bottom'].set_color(K)
    a.plot(aa,y,color=B,lw=3.25,marker='o',ms=7)
    a.set_title(title,fontsize=20,weight=600,pad=12,loc='left')
    a.set_xlabel('α',fontsize=18,labelpad=2)
    for j in (0,-1):
        below = (i==0 and j==0) or (i==1 and j==-1)
        a.annotate(format(y[j],fmt), xy=(aa[j],y[j]),
                   xytext=(0,-10 if below else 9),textcoords='offset points',
                   ha='center',va='top' if below else 'bottom',fontsize=19,
                   color=B,weight=600)
save(fig,'sweep')
# Shared scales within each metric. These are two independent evaluations.
fig=plt.figure(figsize=(9,4.75))
a=fig.add_axes([0,0,1,1]);a.axis('off');a.set(xlim=(0,100),ylim=(0,52))
def label(x,y,t,style='normal',color=K,fs=22,align='left'):
    a.text(x,y,t,fontsize=fs,weight=style,color=color,ha=align,va='center')
for x,title in [(0,'Sampler'),(25,'Diversity (m) ↑'),(64,'Miss rate ↓')]:
    label(x,49,title,600,fs=22)
for i,(f,n,keys,name) in enumerate([('diffusion_planner',48,['dpm_default','ts_only'],'Diffusion Planner'),('flow_planner',32,['flow_official','flow_ts_only'],'Flow-Planner')]):
    obj=data(f); assert obj['K']==16 and obj['num_scenarios']==n
    y=41-22*i
    label(0,y,f'{name}  ({n} scenes)',600,fs=22.5)
    for j,key in enumerate(keys):
        row=obj['summary'][key]
        yc=y-6.4-j*6.3
        color=B if j else K
        label(0,yc,['Official','TS'][j],600 if j else 'normal',color)
        for x,field,scale,fmt,tx in [(25,'pwFDE',4.0,'.2f',60),(64,'Miss%',50.0,'.1f',99.7)]:
            v=row[field]
            a.barh(yc,23.2*v/scale,height=3.0,left=x,color=B if j else '#ACB6C7')
            label(tx,yc,format(v,fmt)+('%' if field=='Miss%' else ''),600 if j else 'normal',color,21.5,'right')
save(fig,'planners')
# Matched nuPlan crosswalk example, from the separate illustration run s021.
d=np.load(base/'data'/'crosswalk.npz',allow_pickle=False)
gt=d['gt']
theta=np.arctan2(*gt[-1,::-1])
R=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
fig=plt.figure(figsize=(9.4,3.1))
for j,(key,label) in enumerate([('official','Official'),('ts1.3','TS, α = 1.3')]):
    a=fig.add_axes([.0+j*.517,.01,.485,.795])
    a.set_aspect('equal');a.axis('off')
    for ln in d['lanes']:
        v=ln[np.abs(ln).sum(-1)>1e-4]
        if len(v)>1:
            a.plot(*(v@R).T,c='#CED1D8',lw=1.5,zorder=0)
    t=gt@R
    tr=d[key]@R
    print('Crosswalk:',label,'best FDE',np.min(np.linalg.norm(tr[:,-1]-t[-1],axis=1)))
    for path in tr:a.plot(*path.T,lw=1.7,color=(B if j else '#616771'),alpha=.6)
    a.plot(*t.T,ls=(0,(4,3)),lw=1.7,color=K)
    a.scatter(*tr[:,-1].T,s=41,facecolor=B if j else '#454c5c',edgecolor='none',zorder=10)
    a.scatter(*t[-1],s=122,marker='*',color='black',edgecolor='white',lw=.55,zorder=11)
    a.add_patch(plt.Circle(t[-1],2,fill=False,color='black',ls=(0,(2,2)),lw=1.9,zorder=11))
    from matplotlib.patches import FancyBboxPatch
    from matplotlib.transforms import Affine2D
    tf=Affine2D().rotate(-theta)+a.transData
    a.add_patch(FancyBboxPatch((-2.55,-1.27),5.1,2.54,boxstyle='round,pad=0.01,rounding_size=.57',fc=K,ec='white',lw=.6,transform=tf,zorder=10))
    for dx in [-1.59,.64]:a.add_patch(Rectangle((dx,-.87),.76,1.74,fc='white',ec='none',transform=tf,zorder=11))
    a.set_xlim(-5,49);a.set_ylim(-16,9)
    a.text(0,1.005,label,transform=a.transAxes,fontsize=22,weight=600,color=B if j else K,va='bottom')
save(fig,'scene')
# ----------------------------------------------------------------------------- driving data augmentation (middle column)
from matplotlib.patches import FancyBboxPatch
import matplotlib.lines, matplotlib.transforms
# Three windows that TS (alpha = 1) adds to the predictor's training data, with the alpha = 0 sample for the same history.
# Agent frame of each window: the car is at the origin facing +x. Data: data/aug_examples.npz (see data/README.md).
e=np.load(base/'data'/'aug_examples.npz',allow_pickle=False); OBS=int(e['obs'])
fig=plt.figure(figsize=(9.4,3.35))
for k in range(3):
    a=fig.add_axes([k*.3445,.0,.311,.80]);a.set_aspect('equal');a.axis('off')
    real,ts,a0=e[f'ex{k}_real'],e[f'ex{k}_ts'],e[f'ex{k}_a0']
    pts=np.concatenate([real,ts,a0]);c=(pts.min(0)+pts.max(0))/2;h=max((pts.max(0)-pts.min(0)).max()/2+5,17)
    a.set_xlim(c[0]-h,c[0]+h);a.set_ylim(c[1]-h,c[1]+h)
    d=e[f'ex{k}_drivable']
    for poly in np.split(d,np.nonzero(np.isnan(d[:,0]))[0]):
        poly=poly[~np.isnan(poly[:,0])]
        if len(poly)>2:a.fill(*poly.T,color='#E4E6EA',lw=0,zorder=0)
    l=e[f'ex{k}_lanes'];a.plot(*l.T,color='white',lw=.8,zorder=1)
    a.plot(*a0[OBS-1:].T,color='#8D939E',lw=2.6,zorder=3,solid_capstyle='round')
    a.plot(*ts[OBS-1:].T,color=B,lw=2.8,zorder=4,solid_capstyle='round')
    a.plot(*real[OBS-1:].T,color=K,lw=1.9,ls=(0,(3,2.2)),zorder=5)
    a.plot(*real[:OBS].T,color=K,lw=2.4,zorder=5,solid_capstyle='round')
    a.add_patch(FancyBboxPatch((-2.3,-1.0),4.6,2.0,boxstyle='round,pad=0.01,rounding_size=.5',fc=K,ec='white',lw=.6,zorder=6))
    for s,col in [(ts,B),(a0,'#8D939E')]:a.scatter(*s[-1],s=34,color=col,zorder=7,edgecolor='none')
handles=[mpl.lines.Line2D([],[],color=K,lw=2.4),mpl.lines.Line2D([],[],color=K,lw=1.9,ls=(0,(3,2.2))),
         mpl.lines.Line2D([],[],color='#8D939E',lw=2.6),mpl.lines.Line2D([],[],color=B,lw=2.8)]
leg=fig.legend(handles,['History','Real future','α = 0','TS, α = 1'],loc='upper left',bbox_to_anchor=(0,1.0),ncol=4,frameon=False,
               fontsize=19,handlelength=1.6,columnspacing=1.3,handletextpad=.5)
leg.get_texts()[3].set_color(B);leg.get_texts()[3].set_fontweight(600)
save(fig,'aug_examples')
# TS - X at matched caution on the held-out test set (5 seeds per method). Data: data/aug_benchmark.json.
# Shows 6 of the 10 pre-registered comparisons; KINR, L0.4, MIN1.0 and HG1.0 were left off the poster (none was significant).
j=data('aug_benchmark');C=j['contrasts']
groups=[('Without a generator',[('R','Real data only'),('OS','Oversample rare real windows'),('NOISE0.3','History noise')]),
        ('Other generators',[('XPL','Transplant a real rare future'),('ADV2','Adversarial perturbation')]),
        ('Same diffusion model',[('A','α = 0 (no tempering)')])]
fig=plt.figure(figsize=(9.2,3.61))
a=fig.add_axes([.455,.2434,.535,.737])
y=0;ticks=[];labels=[];heads=[]
for g,rows in groups:
    heads.append((y,g));y-=.9
    for key,name in rows:
        r=C[key];lo,hi=r['ci_pp'];col=K if (lo>0 or hi<0) else '#8D939E'
        a.plot([lo,hi],[y,y],color=col,lw=3.2,solid_capstyle='round');a.plot(r['delta_pp'],y,'o',color=col,ms=9.5)
        if col==K:a.text(r['delta_pp'],y+.38,f"+{r['delta_pp']:.2f} pp",ha='center',va='bottom',fontsize=18,weight=600,color=K)
        ticks.append(y);labels.append(name);y-=1
    y-=.2
a.axvline(0,color=K,lw=1.3,zorder=0)
for v in (-1.5,-1,-.5,.5,1,1.5,2):a.axvline(v,color='#EEEEEE',lw=1,zorder=-1)
a.set_yticks(ticks,labels,fontsize=18.5);a.tick_params(axis='y',colors=K,pad=10)
for yy,g in heads:a.text(-.035,yy,g,transform=mpl.transforms.blended_transform_factory(a.transAxes,a.transData),ha='right',va='center',fontsize=18.5,weight=600,color=K)
a.set_ylim(y+.55,.6);a.set_xlim(-1.75,2.35);a.set_xticks([-1,0,1,2],['−1','0','+1','+2']);a.tick_params(axis='x',labelsize=18,colors=K)
a.spines['bottom'].set_color(K)
a.set_xlabel('TS minus method, collision rate (pp)',fontsize=18.5,labelpad=8)
a.text(-1.72,0,'← TS collides less',fontsize=17,color=B,va='center')
a.text(2.32,0,'TS collides more →',fontsize=17,color=G,va='center',ha='right')
save(fig,'aug_forest')
# ----------------------------------------------------------------------------- DSRL in a crowded warehouse (right column)
# Paths on the left (demos, BC and TS after RL), travel time during RL and the summary bars on the right. Data: data/warehouse.json, data/warehouse_paths.npz.
# The figure has the width of the column, so font sizes are true points. Positions are in cm from the upper left.
j=data('warehouse');Q=np.load(base/'data'/'warehouse_paths.npz',allow_pickle=False)
W,H=23.4,20.85;fig=plt.figure(figsize=(W/2.54,H/2.54))
def box(x,y,w,h):return fig.add_axes([x/W,1-(y+h)/H,w/W,h/H])
def put(x,y,t,fs=22,weight=600,color=K,ha='left'):fig.text(x/W,1-y/H,t,fontsize=fs,weight=weight,color=color,ha=ha,va='top',linespacing=1.05)
for i,(key,title) in enumerate([('demos','Demos'),('bc','BC after RL'),('ts','TS α=1.5 after RL')]):
    put(.03,i*7.05,title,20,color=B if key=='ts' else K)
    a=box(.03,i*7.05+.92,5.75,5.75);a.set(xlim=(-.8,20.8),ylim=(-.8,20.8),xticks=[],yticks=[])
    for s in a.spines.values():s.set_visible(True);s.set_color('#b9bdc6');s.set_linewidth(1.6)
    for x in (-.5,15.5):
        for y in (-.5,15.5):a.add_patch(Rectangle((x,y),5,5,fc='#dbe4fa',ec=B,lw=1.6,ls=(0,(3,2)),zorder=1.5))  # goal areas
    for x in (4.5,12.5):
        for y in (4.5,12.5):a.add_patch(Rectangle((x,y),3,3,fc='#8f949f',ec='none',zorder=2))  # shelves
    for n,p in enumerate(Q[key].astype(float)):
        p=np.vstack([[10,10],p]);side=key=='demos' and Q['demos_side'][n]
        a.plot(*p.T,color='#4a5870' if key=='demos' else K,lw=1.1 if side else 1.6 if key=='demos' else .9,alpha=.6 if side else .35 if key=='demos' else .16,zorder=3)
    a.plot(10,10,'o',ms=9,color=K,zorder=5)
rows=[('ts_a1.5','TS α=1.5',B,'-',5.4),('ts_a1.0','TS α=1.0','#7FA6F2','-',4.4),('const_0.1','Const 0.1','#5F6673',(0,(3,1.5)),3.4),('density','Density','#A9B1BE','-',3.4),('bc','BC',K,'-',4.4)]
put(6.9,0,'Travel time (lower is better)')
a=box(8.2,1.15,W-8.2,7.4);a.spines['left'].set_visible(True)
for s in ('left','bottom'):a.spines[s].set_linewidth(1.6)
for key,_,c,ls,lw in rows[::-1]:a.plot(np.array(j['decisions'])/1000,j['methods'][key]['curve'],color=c,lw=lw,ls=ls)
a.set(xlim=(0,400),ylim=(22,48));a.set_yticks([25,35,45]);a.set_xticks([0,100,200,300,400],['0','100k','200k','300k','400k']);a.tick_params(length=0,labelsize=19,colors=G);a.get_xticklabels()[-1].set_ha('right')
put(8.2+(W-8.2)/2,9.45,'RL decisions',19,'normal',G,'center')
put(11.65,10.55,'Final\ntime',20);put(16.6,10.55,'On fastest\nlanes',20);put(W,10.55,'Fails\nbefore RL',20,ha='right')
a=box(0,12.45,W,H-12.45);a.axis('off');a.set(xlim=(0,W),ylim=(4.5,-.5))
for i,(key,name,c,ls,lw) in enumerate(rows):
    m=j['methods'][key];k=B if name[:2]=='TS' else K
    a.plot([6.95,7.9],[i,i],color=c,lw=lw,ls=ls);a.text(8.1,i,name,fontsize=20,weight=600 if i==0 else 'normal',color=k,va='center')
    for x,v,scale,t in [(11.65,m['final_time'],13.33,f"{m['final_time']:.1f}"),(16.6,m['fastest_lane_pct'],26.8,f"{m['fastest_lane_pct']:.0f}%")]:
        if v>0:a.barh(i,v/scale,left=x,height=.6,color=c)
        a.text(x+v/scale+.15,i,t,fontsize=22,weight=600,color=k,va='center')
    a.text(W,i,f"{m['fail_before_rl_pct']:.0f}%",fontsize=21,color=k,va='center',ha='right')
save(fig,'warehouse')

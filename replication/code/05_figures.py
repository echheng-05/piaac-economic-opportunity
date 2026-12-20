"""Seven aggregate plots, with consistent colors and no individual respondent data."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parents[1]; F=P/'output/figures'; F.mkdir(exist_ok=True)
D=json.loads((P/'output/tables/page_data.json').read_text())
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18,'axes.axisbelow':True,'axes.titlesize':11,'axes.titleweight':'bold','figure.facecolor':'white','axes.facecolor':'white'})
C=D['countries']; PARENTS=D['parents']; EDS=D['educations']; colors=D['colors']; n=D['n']; navy='#233C53'; teal='#20836C'
def save(fig,name):
    fig.text(.04,.025,f'Source: OECD PIAAC Cycle 1, four-country complete-case sample (n = {n:,}); unweighted.',fontsize=7,color='#536271')
    fig.tight_layout(rect=[0,.10 if name.startswith('fig01') else .06,1,1]);fig.savefig(F/(name+'.png'),dpi=200);fig.savefig(F/(name+'.pdf'));plt.close(fig)
def figax(title,ylabel,xlabel=''):
    fig,ax=plt.subplots(figsize=(6.5,3.8));ax.set(title=title,ylabel=ylabel,xlabel=xlabel);return fig,ax
# Figure 1: faceted distribution (shared scale)
fig,axs=plt.subplots(2,2,figsize=(6.5,4.3),sharex=True,sharey=True)
for country,ax in zip(C,axs.flat):
    a=[x for x in D['hist'] if x['country']==country]
    ax.bar([x['earnings_decile'] for x in a],[100*x['share'] for x in a],color=colors[country])
    ax.set_title(f'{country} (n={sum(x["n"] for x in a):,})');ax.set_xticks(range(1,11));ax.set_ylim(0,20)
fig.supxlabel('Hourly earnings decile (1=lowest, 10=highest)',y=.065);fig.supylabel('Share of complete cases (%)');save(fig,'fig01_earnings_distribution')
# Figure 2: family background by country, numeric × categorical within country
fig,ax=figax('Earnings rank by parental education','Mean hourly earnings decile')
x=np.arange(3)
for i,country in enumerate(C):
    a={q['parent_education']:q for q in D['countryParent'] if q['country']==country}
    ax.bar(x+(i-1.5)*.19,[a[p]['mean_decile'] for p in PARENTS],.18,label=country,color=colors[country])
ax.set_xticks(x,['Below upper\nsecondary','Secondary /\npost-secondary','Tertiary']);ax.set_ylim(0,10);ax.legend(ncol=2,loc='upper left',fontsize=8);save(fig,'fig02_parent_country')
# Figure 3: own education distribution, boxplot summary pooled across sample
fig,ax=figax('Earnings rank spread by respondent education','Hourly earnings decile')
# country panel groups, compare distributions by grouped category
for i,country in enumerate(C):
    a={q['education']:q for q in D['box'] if q['country']==country}
    st=[{'med':a[e]['median'],'q1':a[e]['q1'],'q3':a[e]['q3'],'whislo':a[e]['low'],'whishi':a[e]['high'],'fliers':[]} for e in EDS]
    bp=ax.bxp(st,positions=x+(i-1.5)*.19,widths=.15,patch_artist=True,showfliers=False,manage_ticks=False)
    for b in bp['boxes']:b.set(facecolor=colors[country],edgecolor=colors[country],alpha=.8)
    for line in bp['medians']:line.set(color='white',linewidth=1.5)
    ax.plot([],[],color=colors[country],lw=6,label=country)
ax.set_xticks(x,['Below upper\nsecondary','Upper / post-\nsecondary','Tertiary']);ax.set_ylim(.5,10.5);ax.legend(ncol=4,fontsize=7,loc='upper center',bbox_to_anchor=(.5,-.18));save(fig,'fig03_own_education')
# Figure 4: binned scatter; groups <30 hidden in both formats
fig,ax=figax('Numeracy and earnings rank','Mean hourly earnings decile','Mean numeracy score within bin')
for country in C:
    a=[q for q in D['num'] if q['country']==country and q['n']>=30]
    ax.scatter([q['skill'] for q in a],[q['mean_decile'] for q in a],s=[16+q['n']*.055 for q in a],alpha=.83,label=country,color=colors[country],edgecolor='white')
ax.set_ylim(0,10);ax.legend(fontsize=8,ncol=2);ax.text(.01,.02,'Only bins with n ≥ 30; marker size reflects count.',transform=ax.transAxes,fontsize=8);save(fig,'fig04_numeracy')
# Figure 5: categorical-by-categorical stacked bar
fig,ax=figax('Respondent education within parental education groups','Share of group (%)')
a=np.array(D['crossShares'])*100;left=np.zeros(3); palette=['#A9B7C6','#5B829C','#22465B']
for i,e in enumerate(EDS):
    ax.bar(x,a[:,i],bottom=left,label=e,color=palette[i]);left+=a[:,i]
ax.set_xticks(x,['Below upper\nsecondary','Secondary /\npost-secondary','Tertiary']);ax.set_ylim(0,100);ax.legend(fontsize=7,loc='upper center',bbox_to_anchor=(.5,-.15),ncol=3);save(fig,'fig05_education_cross')
# Figure 6: age as ordered categories (no line extrapolation)
fig,ax=figax('Top-earner share across age groups','Share in hourly deciles 9–10 (%)','Age group')
for country in C:
    a={q['age_group']:q for q in D['age'] if q['country']==country}
    ax.plot(range(5),[100*a[e]['top_share'] for e in D['ages']],'-o',color=colors[country],label=country)
ax.set_xticks(range(5),D['ages']);ax.set_ylim(0,45);ax.legend(ncol=2,fontsize=8);save(fig,'fig06_age')
# Figure 7: correlation matrix
fig,ax=plt.subplots(figsize=(6.5,4.8));m=np.array(D['correlation'])
im=ax.imshow(m,vmin=-1,vmax=1,cmap='RdBu_r');ax.grid(False)
ax.set_xticks(range(len(m)),D['correlationLabels'],rotation=35,ha='right');ax.set_yticks(range(len(m)),D['correlationLabels'])
for i in range(len(m)):
    for j in range(len(m)):ax.text(j,i,f'{m[i,j]:.2f}',ha='center',va='center',color='white' if abs(m[i,j])>.6 else '#17212b')
fig.colorbar(im,ax=ax,shrink=.8,label='Pearson r');save(fig,'fig07_correlation')

"""Compute numbered aggregate EDA tables and data for directly coded interactive views."""
import json
from pathlib import Path
import pandas as pd
import numpy as np
P=Path(__file__).resolve().parents[1]; O=P/'output/tables'; D=pd.read_csv(P/'data/processed/analysis_private.csv')
COUNTRIES=['France','Spain','Germany','United States']
PARENTS=['Below upper secondary','Secondary / post-secondary','Tertiary']
EDS=['Below upper secondary','Upper / post-secondary','Tertiary']
AGES=['16–24','25–34','35–44','45–54','55–65']
COLORS={'France':'#2671AB','Spain':'#B76621','Germany':'#20836C','United States':'#785B9C'}
def summary(cols):
    return D.groupby(cols,observed=True).agg(n=('earnings_decile','size'),mean_decile=('earnings_decile','mean'),top_share=('top_earner','mean'),mean_numeracy=('numeracy','mean'),mean_literacy=('literacy','mean'),mean_readiness=('readiness','mean'),training_share=('training_yes','mean')).reset_index()
def save(name,x):
    if 'n' in x:x=x.assign(small_group=x.n<30)
    x.to_csv(O/(name+'.csv'),index=False)
    return x
def rec(x):return json.loads(x.to_json(orient='records'))
def box(g):
    a=g.earnings_decile; q=a.quantile([.25,.5,.75]); lo,hi=q.iloc[0],q.iloc[2]; iqr=hi-lo
    return pd.Series(dict(n=len(a),q1=lo,median=q.iloc[1],q3=hi,low=a[a>=lo-1.5*iqr].min(),high=a[a<=hi+1.5*iqr].max()))
hist=D.groupby(['country','earnings_decile']).size().rename('n').reset_index()
hist['share']=hist.n/hist.groupby('country').n.transform('sum')
hist=save('q01_earnings_distribution',hist)
numvars=['earnings_decile','top_earner','literacy','numeracy','readiness','training_yes']
q2=pd.DataFrame([{'variable':v,'n':D[v].count(),'mean':D[v].mean(),'sd':D[v].std(),'median':D[v].median(),'minimum':D[v].min(),'maximum':D[v].max(),'q1':D[v].quantile(.25),'q3':D[v].quantile(.75)} for v in numvars])
save('q02_numeric_summary',q2)
parent=save('q03_parent_education',summary(['parent_education']))
edu=save('q04_education',summary(['education']))
nb=D.assign(skill_bin=pd.cut(D.numeracy,[0,150,200,250,300,350,400,500],right=False))
num=nb.groupby(['country','skill_bin'],observed=True).agg(n=('earnings_decile','size'),skill=('numeracy','mean'),mean_decile=('earnings_decile','mean'),top_share=('top_earner','mean')).reset_index()
num['skill_bin']=num.skill_bin.astype(str); num.loc[num.n<30,['skill','mean_decile','top_share']]=np.nan; num=save('q05_numeracy',num)
ready=D.assign(readiness_band=pd.cut(D.readiness,[-np.inf,1.5,2.5,3.5,np.inf],labels=['Below 1.5','1.5–2.49','2.5–3.49','3.5+'],right=False))
r=ready.groupby('readiness_band',observed=True).agg(n=('earnings_decile','size'),mean_decile=('earnings_decile','mean'),top_share=('top_earner','mean')).reset_index();save('q06_readiness',r)
train=save('q07_training',summary(['training']))
cp=save('q08_country_parent',summary(['country','parent_education']))
age=save('q09_age',summary(['country','age_group']))
ct=pd.crosstab(D.parent_education,D.education).reindex(index=PARENTS,columns=EDS)
ct.index.name='parent_education';ct.to_csv(O/'q10_education_cross_counts.csv')
ct.div(ct.sum(axis=1),axis=0).to_csv(O/'q10_education_cross_shares.csv')
country=save('q11_country',summary(['country']))
corr=D[numvars].corr();corr.to_csv(O/'q12_correlations.csv')
pairs=[(a,b,corr.loc[a,b]) for i,a in enumerate(numvars) for b in numvars[i+1:]]
pd.DataFrame(sorted([{'variable_1':a,'variable_2':b,'correlation':v,'n':len(D)} for a,b,v in pairs if abs(v)>=.2],key=lambda x:-abs(x['correlation']))).to_csv(O/'correlation_pairs.csv',index=False)
boxrows=[]
for country_name,grp in D.groupby('country'):
    for ed,g in grp.groupby('education'):
        boxrows.append({'country':country_name,'education':ed,**box(g).to_dict()})
boxes=save('box_statistics',pd.DataFrame(boxrows))
explorer=save('explorer_summary',summary(['country','parent_education','education']))
data=dict(n=len(D),countries=COUNTRIES,parents=PARENTS,educations=EDS,ages=AGES,colors=COLORS,hist=rec(hist),parent=rec(parent),edu=rec(edu),num=rec(num),readiness=rec(r),training=rec(train),countryParent=rec(cp),age=rec(age),cross=ct.values.tolist(),crossShares=ct.div(ct.sum(axis=1),axis=0).values.tolist(),correlation=corr.values.tolist(),correlationLabels=['Earnings decile','Top earner','Literacy','Numeracy','Readiness','Training (0/1)'],country=rec(country),box=rec(boxes),explorer=rec(explorer))
(O/'page_data.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
print('Correlation matrix, n=',len(D));print(corr.round(3))
print('Country/parent results');print(cp[['country','parent_education','n','mean_decile','top_share']].to_string(index=False))

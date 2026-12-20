"""Two OLS models on the same complete-case data. Run only after choosing predictors.
No train/test split, probability clipping, or causal claims.
The student confirmed this six-predictor specification on December 19.
Numeracy is a simplified mean of ten plausible values, not an individual test score. Interpret only as a classroom sample association; not individual prediction.
"""
from pathlib import Path
import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parents[1]; O=P/'output/tables';F=P/'output/figures'
d=pd.read_csv(P/'data/processed/analysis_private.csv')
features=[('parent_education','Secondary / post-secondary'),('parent_education','Tertiary'),
          ('education','Upper / post-secondary'),('education','Tertiary'),
          ('age_group','25–34'),('age_group','35–44'),('age_group','45–54'),('age_group','55–65'),
          ('country','Spain'),('country','Germany'),('country','United States')]
names=['Intercept','Numeracy (10 points)','Readiness (1 index unit)']+[f'{v}: {k}' for v,k in features]
def design(df):
    return np.column_stack([np.ones(len(df)),df.numeracy/10,df.readiness]+[df[v].eq(k).astype(int) for v,k in features])
def fit(y,X):
    b=np.linalg.lstsq(X,y,rcond=None)[0];pred=X@b;res=y-pred
    return b,pred,res,1-(res@res)/((y-y.mean())@(y-y.mean())),float(np.sqrt(np.mean(res**2)))
def main():
    X=design(d);assert np.linalg.matrix_rank(X)==len(names)
    y=d.earnings_decile.to_numpy(float);z=d.top_earner.to_numpy(float)
    b1,p1,e1,r1,rmse=fit(y,X);b2,p2,e2,r2,rmse2=fit(z,X)
    yes=p2>=.5;actual=z==1
    cm=[[int((~actual&~yes).sum()),int((~actual&yes).sum())],[int((actual&~yes).sum()),int((actual&yes).sum())]]
    out=int(((p2<0)|(p2>1)).sum())
    metrics=dict(n=len(d),r2_decile=r1,rmse_decile=rmse,r2_lpm=r2,lpm_min=float(p2.min()),lpm_max=float(p2.max()),outside_count=out,outside_share=out/len(d),accuracy=float(np.mean(yes==actual)),majority_accuracy=max(float(z.mean()),1-float(z.mean())),observed_yes=float(z.mean()),predicted_yes=float(p2.mean()),confusion=cm)
    assert np.isclose(z.mean(),p2.mean())
    coef=pd.DataFrame({'term':names,'earnings_decile_coefficient':b1,'top_probability_coefficient':b2})
    coef.to_csv(O/'model_coefficients.csv',index=False)
    pd.DataFrame([metrics]).drop(columns='confusion').to_csv(O/'model_metrics.csv',index=False)
    pd.DataFrame(cm,index=['Actual no','Actual yes'],columns=['Predicted no','Predicted yes']).to_csv(O/'classification_table.csv')
    # Contrasting plausible profiles (not actual identified respondents)
    sc=pd.DataFrame([
        {'scenario':'A — lower educational attainment','country':'France','parent_education':'Below upper secondary','education':'Below upper secondary','age_group':'35–44','numeracy':230,'readiness':2.0},
        {'scenario':'B — middle educational attainment','country':'France','parent_education':'Secondary / post-secondary','education':'Upper / post-secondary','age_group':'35–44','numeracy':270,'readiness':2.0},
        {'scenario':'C — tertiary educational attainment','country':'France','parent_education':'Tertiary','education':'Tertiary','age_group':'35–44','numeracy':310,'readiness':2.0}])
    sX=design(sc);sc['predicted_decile']=sX@b1;sc['predicted_probability']=sX@b2
    sc['outside_observed_marginal_range']=[any(not d[v].min()<=row[v]<=d[v].max() for v in ['numeracy','readiness']) or any(row[v] not in set(d[v]) for v in ['country','parent_education','education','age_group']) for _,row in sc.iterrows()]
    sc.to_csv(O/'scenario_predictions.csv',index=False)
    # Verify three in-sample records privately; no real rows included in public output.
    for i in [0,len(d)//2,len(d)-1]:
        assert np.isclose(sum(X[i]*b1),p1[i]) and np.isclose(sum(X[i]*b2),p2[i])
    pd.DataFrame({'term':names,'scenario_A_design':sX[0],'rank_contribution':sX[0]*b1,'probability_contribution':sX[0]*b2}).to_csv(O/'scenario_A_arithmetic.csv',index=False)
    # Aggregate plots rather than publish respondent-level predictions.
    # 2D histogram actual x predicted, and residual x fitted, both use counts.
    xedges=np.linspace(min(0,p1.min()),max(10,p1.max()),26); yedges=np.arange(.5,11.5,1)
    a,_,_=np.histogram2d(p1,y,bins=[xedges,yedges])
    redges=np.linspace(e1.min(),e1.max(),26); residual,_,_=np.histogram2d(p1,e1,bins=[xedges,redges])
    pedges=np.linspace(min(0,p2.min()),max(1,p2.max()),31)
    no,_=np.histogram(p2[~actual],bins=pedges);yt,_=np.histogram(p2[actual],bins=pedges)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'grid.alpha':.18})
    def save(fig,name):
        fig.text(.04,.025,f'Source: OECD PIAAC Cycle 1; in-sample, n={len(d):,}.',fontsize=7,color='#536271')
        fig.tight_layout(rect=[0,.06,1,1]);fig.savefig(F/(name+'.png'),dpi=200);fig.savefig(F/(name+'.pdf'));plt.close(fig)
    fig,ax=plt.subplots(figsize=(6.5,3.8));q=ax.pcolormesh(xedges,yedges,a.T,cmap='Blues');ax.plot([1,10],[1,10],'--',color='#B76621');ax.set(xlabel='Predicted hourly earnings decile',ylabel='Actual hourly earnings decile',title='Predicted versus actual earnings rank');fig.colorbar(q,ax=ax,label='Respondents per bin');save(fig,'fig08_actual_predicted')
    fig,ax=plt.subplots(figsize=(6.5,3.8));q=ax.pcolormesh(xedges,redges,residual.T,cmap='Blues');ax.axhline(0,ls='--',color='#B76621');ax.set(xlabel='Predicted hourly earnings decile',ylabel='Residual (actual − predicted decile)',title='Prediction errors by fitted rank');fig.colorbar(q,ax=ax,label='Respondents per bin');save(fig,'fig09_residuals')
    fig,ax=plt.subplots(figsize=(6.5,3.8));ax.stairs(no/no.sum()*100,pedges,label='Actual no',color='#2671AB',linewidth=2);ax.stairs(yt/yt.sum()*100,pedges,label='Actual yes',color='#B76621',linewidth=2);ax.axvline(.5,color='black',ls='--',label='0.5 cutoff');ax.set(xlabel='Unclipped predicted probability',ylabel='Share within actual class (%)',title='Linear probability model: predicted probability by class');ax.legend();save(fig,'fig10_lpm_distribution')
    page=json.loads((O/'page_data.json').read_text())
    page['models']={'metrics':metrics,'coefficients':json.loads(coef.to_json(orient='records')),'scenarios':json.loads(sc.to_json(orient='records')),'predictedActual':{'x':xedges.tolist(),'y':yedges.tolist(),'counts':a.tolist()},'residual':{'x':xedges.tolist(),'y':redges.tolist(),'counts':residual.tolist()},'lpm':{'edges':pedges.tolist(),'no':(no/no.sum()*100).tolist(),'yes':(yt/yt.sum()*100).tolist()}}
    (O/'page_data.json').write_text(json.dumps(page,ensure_ascii=False))
    print(json.dumps(metrics,indent=2));print(coef.to_string(index=False));print(sc.to_string(index=False))
if __name__=='__main__':main()

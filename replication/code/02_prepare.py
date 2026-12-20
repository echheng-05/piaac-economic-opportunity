"""Audit and clean the uploaded PIAAC Cycle 1 data; no imputation or silent exclusions."""
from pathlib import Path
import hashlib,json
import pandas as pd
import numpy as np
from importlib import import_module
files=import_module('01_download')
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw'; OUT=ROOT/'output/tables'; DOC=ROOT.parent/'documentation'; PROC=ROOT/'data/processed'
for p in [OUT,DOC,PROC]:p.mkdir(parents=True,exist_ok=True)
PV=[f'PV{k}{i}' for k in ['LIT','NUM'] for i in range(1,11)]
KEEP=['CNTRYID','SEQID','EARNHRDCL','PARED','EDCAT6','AGEG10LFS','GENDER_R','READYTOLEARN','NFE12']+PV
COUNTRIES={'France':250,'Spain':724,'Germany':276,'United States':840}
PARENT={1:'Below upper secondary',2:'Secondary / post-secondary',3:'Tertiary'}
EDU={1:'Below upper secondary',2:'Upper / post-secondary',3:'Upper / post-secondary',4:'Tertiary',5:'Tertiary',6:'Tertiary',7:'Tertiary'}
AGE={1:'16–24',2:'25–34',3:'35–44',4:'45–54',5:'55–65'}
GENDER={1:'Male',2:'Female'}
def valid(s,values):
    return s.where(s.isin(values))
def run():
    pieces=[]; provenance=[]; audit=[]; logs=[]; missing=[]; column_audit=[]
    for country,name in files.FILES.items():
        p=RAW/name
        if not p.exists():raise FileNotFoundError(f'{p} missing: run replication/code/01_download.py')
        # Audit every original column; keep data memory use modest.
        raw=pd.read_csv(p,low_memory=False)
        n,k=raw.shape
        for c in raw.columns:
            s=raw[c]
            # literal nonnumeric PIAAC missing tokens; string categories can be valid, so report separately
            blanks=int(s.isna().sum())
            token=int(s.astype(str).isin(['V','D','R','N','A','B','U','Z','.V','.D','.R','.N','.A','.B','.U','.Z']).sum()) if s.dtype=='object' else 0
            column_audit.append(dict(country=country,column=c,dtype=str(s.dtype),blank_count=blanks,possible_missing_token_count=token,blank_share=blanks/n))
        assert not raw[['CNTRYID','SEQID']].duplicated().any()
        provenance.append(dict(country=country,file=name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),rows=n,columns=k,url=files.BASE+name))
        x=raw[KEEP].apply(pd.to_numeric,errors='coerce')
        assert (x.CNTRYID==COUNTRIES[country]).all(),f'Unexpected country code in {name}'
        y=pd.DataFrame({'country':country,'earnings_decile':valid(x.EARNHRDCL,range(1,11)),
              'parent_education':valid(x.PARED,PARENT).map(PARENT),
              'education':valid(x.EDCAT6,EDU).map(EDU),
              'age_group':valid(x.AGEG10LFS,AGE).map(AGE),
              'gender':valid(x.GENDER_R,GENDER).map(GENDER),
              'readiness':x.READYTOLEARN,
              'training':valid(x.NFE12,[0,1]).map({0:'No',1:'Yes'}),
              'literacy':x[[f'PVLIT{i}' for i in range(1,11)]].mean(axis=1,skipna=False),
              'numeracy':x[[f'PVNUM{i}' for i in range(1,11)]].mean(axis=1,skipna=False)})
        for c in y:
            missing.append({'country':country,'variable':c,'invalid_or_missing':int(y[c].isna().sum()),'raw_rows':n})
        logs.append(dict(country=country,step='Select columns; convert documented missing tokens to NA; harmonize categories; calculate PV means',before=n,removed=0,after=n,reason='Retain common measures; original raw files untouched'))
        before=n
        for c in ['earnings_decile','parent_education','education','age_group','gender','readiness','training','literacy','numeracy']:
            y=y.loc[y[c].notna()].copy()
            after=len(y)
            logs.append(dict(country=country,step=f'Exclude missing or invalid {c}',before=before,removed=before-after,after=after,reason='Use one consistent complete-case sample; no missing records imputed'))
            before=after
        y['top_earner']=(y.earnings_decile>=9).astype(int)
        y['numeracy_10']=y.numeracy/10
        y['literacy_10']=y.literacy/10
        y['training_yes']=(y.training=='Yes').astype(int)
        y['earnings_decile']=y.earnings_decile.astype(int)
        logs.append(dict(country=country,step='Derive binary top-earner and scaled skill predictors',before=before,removed=0,after=before,reason='Top earners: hourly deciles 9 and 10; skills expressed in 10-point increments'))
        audit.append({'country':country,'raw_rows':n,'raw_columns':k,'valid_earnings':int(x.EARNHRDCL.isin(range(1,11)).sum()),'complete_rows':len(y),'removed':n-len(y)})
        pieces.append(y)
    d=pd.concat(pieces,ignore_index=True)
    d.to_csv(PROC/'analysis_private.csv',index=False)
    for name,rows in [('file_facts',provenance),('sample_accounting',audit),('missingness',missing),('wrangling_steps',logs),('raw_column_audit',column_audit)]:
        pd.DataFrame(rows).to_csv(OUT/(name+'.csv'),index=False)
    assert len(d)==sum(a['complete_rows'] for a in audit)
    assert not d.isna().any().any()
    assert d.earnings_decile.between(1,10).all()
    assert set(d.top_earner)=={0,1}
    assert ((d.earnings_decile>=9)==d.top_earner).all()
    for a in audit:
        steps=[l for l in logs if l['country']==a['country']]
        assert sum(l['removed'] for l in steps)==a['removed']
        assert all(l['before']-l['removed']==l['after'] for l in steps)
    print('Validation PASS; raw',sum(a['raw_rows'] for a in audit),'complete',len(d))
    print(pd.DataFrame(audit).to_string(index=False))
if __name__=='__main__':run()

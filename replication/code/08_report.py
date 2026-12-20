"""Build numeric LaTeX fragments from saved tables and copy charts; compile if possible."""
from pathlib import Path
import shutil,subprocess
import pandas as pd
P=Path(__file__).resolve().parents[1];R=P/'output/latex';O=P/'output/tables';F=P/'output/figures'
R.mkdir(parents=True,exist_ok=True)
def esc(s):
    return str(s).replace('&',r'\&').replace('%',r'\%').replace('_',r'\_').replace('–','--').replace('—','---')
def put(name,s):
    labels={'sample_table':'sample','cleaning_table':'clean','distribution_facts':'distribution','parent_table':'parent','education_table':'education','learning_table':'training','corr_table':'corr','codebook_table':'codebook'}
    captions={'sample':'Raw and retained cases by country','clean':'Sequential row exclusions','distribution':'Hourly earnings ranks by country','parent':'Earnings by parental education','education':'Earnings by own education','training':'Nonformal training and earnings','corr':'Pairwise Pearson correlations','codebook':'Selected variables and coding'}
    key=labels.get(name.removesuffix('.tex'))
    if key:
        s=s.replace('\\begin{center}',r'\begin{table}[H]\centering\caption{'+captions[key]+r'}\label{tab:'+key+'}',1).replace('\\end{center}',r'\end{table}',1)
    (R/name).write_text(s)
def tbl(head,rows,caption=''):
    c='l'+'r'*(len(head)-1)
    return '\\begin{center}\\small\\begin{tabular}{'+c+'}\\toprule\n'+' & '.join(esc(h) for h in head)+r' \\ \midrule'+'\n'+'\n'.join(' & '.join(esc(v) for v in row)+r' \\' for row in rows)+'\n\\bottomrule\\end{tabular}\\par\n'+(esc(caption)+'\n' if caption else '')+'\\end{center}\n'
fmt=lambda x:f'{x:,.0f}'
p=lambda x:f'{x:.1%}'
r=lambda x:f'{x:.2f}'
a=pd.read_csv(O/'sample_accounting.csv')
put('sample_table.tex',tbl(['Country','Raw','Valid rank','Complete','Removed'],[[row.country,fmt(row.raw_rows),fmt(row.valid_earnings),fmt(row.complete_rows),fmt(row.removed)] for row in a.itertuples()]+[['Total',fmt(a.raw_rows.sum()),fmt(a.valid_earnings.sum()),fmt(a.complete_rows.sum()),fmt(a.removed.sum())]],'Counts calculated directly from raw and processed files. Each source has 1,328 columns.'))
l=pd.read_csv(O/'wrangling_steps.csv')
z=l.groupby('step',sort=False).removed.sum()
put('cleaning_table.tex',tbl(['Sequential exclusion','Removed'],[[k.replace('Exclude missing or invalid ','')[:48],fmt(v)] for k,v in z.items() if v>0],'Counts are sequential and mutually exclusive.'))
q=pd.read_csv(O/'q11_country.csv')
parent=pd.read_csv(O/'q03_parent_education.csv')
edu=pd.read_csv(O/'q04_education.csv')
train=pd.read_csv(O/'q07_training.csv')
n=int(a.complete_rows.sum())
lo=parent[parent.parent_education=='Below upper secondary'].iloc[0];hi=parent[parent.parent_education=='Tertiary'].iloc[0]
el=edu[edu.education=='Below upper secondary'].iloc[0];eh=edu[edu.education=='Tertiary'].iloc[0]
put('executive_facts.tex',esc(f'Working factual summary: {a.raw_rows.sum():,} original respondents; {n:,} complete cases. Mean hourly earnings decile was {lo.mean_decile:.2f} for respondents whose parents had below-upper-secondary education (n={int(lo.n):,}) and {hi.mean_decile:.2f} for respondents with a tertiary-educated parent (n={int(hi.n):,}). For own education, the corresponding mean deciles were {el.mean_decile:.2f} and {eh.mean_decile:.2f} (n={int(el.n):,} and {int(eh.n):,}).')+'\n')
put('distribution_facts.tex',tbl(['Country','n','Mean rank','Top share'],[[x.country,fmt(x.n),r(x.mean_decile),p(x.top_share)] for x in q.itertuples()]))
put('parent_table.tex',tbl(['Parent education','n','Mean rank','Top share'],[[x.parent_education,fmt(x.n),r(x.mean_decile),p(x.top_share)] for x in parent.itertuples()]))
put('education_table.tex',tbl(['Own education','n','Mean rank','Top share'],[[x.education,fmt(x.n),r(x.mean_decile),p(x.top_share)] for x in edu.itertuples()]))
put('learning_table.tex',tbl(['Training participation','n','Mean rank','Top share'],[[x.training,fmt(x.n),r(x.mean_decile),p(x.top_share)] for x in train.itertuples()]))
c=pd.read_csv(O/'q12_correlations.csv',index_col=0);labels=['Rank','Top','Literacy','Numeracy','Readiness','Training']
put('corr_table.tex',tbl(['Measure']+labels,[[lab]+[r(v) for v in vals] for lab,vals in zip(labels,c.values)]))
put('codebook_table.tex',tbl(['Measure','Source','Coding'],[['Country','CNTRYID','four countries'],['Hourly rank','EARNHRDCL','1 to 10'],['Top earner','derived','9 or 10 = yes'],['Parent education','PARED','three groups'],['Own education','EDCAT6','three broad groups'],['Age band','AGEG10LFS','five bands'],['Readiness','READYTOLEARN','index'],['Training','NFE12','yes/no'],['Numeracy','PVNUM1–10','PV mean'],['Literacy','PVLIT1–10','PV mean']]))
if (O/'model_metrics.csv').exists() and 'models' in __import__('json').loads((O/'page_data.json').read_text()):
    m=pd.read_csv(O/'model_metrics.csv').iloc[0];coef=pd.read_csv(O/'model_coefficients.csv');sc=pd.read_csv(O/'scenario_predictions.csv')
    put('model_results.tex',esc(f'Both fitted OLS models use {int(m.n):,} observations. The decile model R-squared is {m.r2_decile:.3f}; RMSE is {m.rmse_decile:.3f} deciles. The linear probability model R-squared is {m.r2_lpm:.3f}; accuracy {m.accuracy:.1%} vs majority baseline {m.majority_accuracy:.1%}; outside [0,1] {int(m.outside_count):,} ({m.outside_share:.1%}). Estimated probabilities range from {m.lpm_min:.3f} to {m.lpm_max:.3f}.')+'\n'+tbl(['Coefficient','Rank OLS','Probability OLS'],[[x.term,f'{x.earnings_decile_coefficient:.4f}',f'{x.top_probability_coefficient:.4f}'] for x in coef.itertuples()])+'\\clearpage\n'+r'\plot{fig08_actual_predicted.pdf}{Predicted and actual ranks, aggregated counts.}{fig:fit}'+'\n'+r'\plot{fig09_residuals.pdf}{Residuals against fitted values.}{fig:resid}'+'\n\\clearpage\n'+r'\plot{fig10_lpm_distribution.pdf}{Unclipped probability distributions by actual class.}{fig:lpm}'+'\n'+tbl(['Scenario','Fitted rank','Probability'],[[x.scenario,r(x.predicted_decile),p(x.predicted_probability)] for x in sc.itertuples()])+'')
else:
    put('model_results.tex','Models not generated. Run the master script with --models.')
if (O/'model_metrics.csv').exists() and 'models' in __import__('json').loads((O/'page_data.json').read_text()):
    cp=pd.read_csv(O/'classification_table.csv',index_col=0)
    coefficient=pd.read_csv(O/'model_coefficients.csv')
    eq = []
    terms=['N','R','P_2','P_3','E_2','E_3','A_2','A_3','A_4','A_5','S','G','U']
    for col,label in [('earnings_decile_coefficient',r'\hat y'),('top_probability_coefficient',r'\hat p')]:
        b=coefficient[col].to_list()
        # split equation into two lines, preserving signs
        pieces=[('%+.4f'%v)+t for v,t in zip(b[1:],terms)]
        eq.append(r'\begin{equation}\label{eq:'+('fittedRank' if label==r'\hat y' else 'fittedLpm')+r'}\begin{aligned}'+label+' &='+f'{b[0]:.4f}'+''.join(pieces[:6])+r'\\ &'+''.join(pieces[6:])+r'\end{aligned}\end{equation}')
    text=(R/'model_results.tex').read_text()
    text=text.replace('\\clearpage', '\\section*{Fitted equations and classification}\n'+
        'N is numeracy in 10-point increments, R is the readiness index. P, E, A are indicator variables for parental education, respondent education and age bands (excluding the first category); S, G, U indicate Spain, Germany and the USA, with France as reference. Each indicator equals one for its named group and zero otherwise. '+''.join(eq)+tbl(['Actual class','Predicted no','Predicted yes'],[[i,*[fmt(v) for v in row]] for i,row in cp.iterrows()])+'\\clearpage',1)
    for k,caption in [('coefficients','OLS fitted coefficients'),('classification','Classification at the 0.5 cutoff'),('scenarios','Three illustrative respondent profiles')]:
        text=text.replace('\\begin{center}',r'\begin{table}[H]\centering\caption{'+caption+r'}\label{tab:'+k+'}',1).replace('\\end{center}',r'\end{table}',1)
    put('model_results.tex',text)
# Derive the narrative facts as macros from output CSVs.
from subprocess import run
run([__import__('sys').executable,str(Path(__file__).with_name('08a_narrative_facts.py'))],check=True)
print('LaTeX fragments and narrative facts generated; compile main.tex from project root.')

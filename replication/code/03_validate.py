"""Read-only validation of processed data and cleaning ledger."""
from pathlib import Path
import pandas as pd
P=Path(__file__).resolve().parents[1]
d=pd.read_csv(P/'data/processed/analysis_private.csv')
a=pd.read_csv(P/'output/tables/sample_accounting.csv')
l=pd.read_csv(P/'output/tables/wrangling_steps.csv')
checks={
    'no missing values':not d.isna().any().any(),
    'count equals ledger':len(d)==a.complete_rows.sum(),
    'all exclusions reconciled':bool((l.before-l.removed==l.after).all() and l.removed.sum()==a.removed.sum()),
    'country levels':set(d.country)=={'France','Spain','Germany','United States'},
    'earnings valid':d.earnings_decile.isin(range(1,11)).all(),
    'top-earner valid':((d.earnings_decile>=9)==d.top_earner).all(),
    'parent categories':set(d.parent_education)=={'Below upper secondary','Secondary / post-secondary','Tertiary'},
    'education categories':set(d.education)=={'Below upper secondary','Upper / post-secondary','Tertiary'},
    'age groups':set(d.age_group)=={'16–24','25–34','35–44','45–54','55–65'},
    'gender categories':set(d.gender)=={'Male','Female'},
    'training indicator':((d.training=='Yes')==d.training_yes).all(),
    'literacy & numeracy scale range':d.literacy.between(0,500).all() and d.numeracy.between(0,500).all(),
    'skill rescaling':((d.numeracy_10-d.numeracy/10).abs()<1e-8).all() and ((d.literacy_10-d.literacy/10).abs()<1e-8).all(),
}
for name,value in checks.items(): print('PASS' if value else 'FAIL',name)
assert all(checks.values()),'Validation failed'

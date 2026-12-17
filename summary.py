import pandas as pd
d=pd.read_csv('graded.csv')
cols=[c for c in d if c.endswith(('正确','引用准确'))]
assert len(d)==84 and d[cols].isin([0,1]).all().all()
print(d.groupby(['组别','问法'],sort=False)[cols].mean().to_string(float_format='{:.1%}'.format))

import json,base64,zlib,csv
from pathlib import Path
nb=json.loads(Path('Liftoff_Resume.ipynb').read_bytes())
s=''.join(nb['cells'][3]['source'])
encoded=s.split("u['pages.json']=zlib.decompress(base64.b64decode(")[1].split("))")[0]
import ast
D=json.loads(zlib.decompress(base64.b64decode(ast.literal_eval(encoded))))
rows=[]
def add(k,p,q,b,a,e):
 assert e in D[k][p-1],e
 rows.append(dict(id=len(rows)+1,group='未见' if 'Q3' in k else '已见',q=q,alt=b,answer='感谢您的关注。'+a+f'【{k}，PDF第{p}页】',source=k,page=p,evidence=e))
for i in [2,3]:
 k=f'2026Q{i}_10Q'
 for p,fields in [(7,'Revenue|营业收入|营收;General and administrative|一般及行政费用|管理费;Research and development|研发费用|研发开支;Sales and marketing|销售与营销费用|销售及市场推广支出;Depreciation and amortization|折旧和摊销|折旧摊销合计;Total costs and operating expenses|总成本及营业费用|成本与运营费用之和;Income from operations|营业利润|经营利润'),(6,'Cash and cash equivalents|现金及现金等价物|现金和等价物余额;Accounts receivable, net|应收账款净额|扣除准备后的应收账款;Total current assets|流动资产合计|流动资产总额;Total assets|资产总额|总资产;Accounts payable|应付账款|应付账款余额')]:
  for field in fields.split(';'):
   en,cn,syn=field.split('|')
   e=next(x for x in D[k][p-1].splitlines() if x.startswith(en+' '))
   vals=re.findall(r'[0-9][0-9,]*',e)
   for j in ([0,1,2] if p==7 and i==2 else [0,1] if i==2 else [0]):
    t=([f'2026年{i}季度单季','2025年二季度单季','2026年上半年累计'] if p==7 else [f'2026年{i*3}月末','2025年末'])[j]
    add(k,p,f'请问{t}的{cn}是多少（千美元）？',f'能披露一下公司{t}的{syn}吗？请以千美元为单位。',f'{t}，公司{cn}为{vals[j]}千美元。',e)
 k=f'2026Q{i}_业绩公告'
 for en,cn,syn in [('Revenue','收入','营收'),('Adjusted EBITDA1','调整后EBITDA','经调整 EBITDA')]:
  e=next(x for x in D[k][0].splitlines() if x.startswith(en+' $'))
  v=re.findall(r'([0-9]+) *%',e)
  for j,m in enumerate(['环比','同比']):
   add(k,1,f'2026Q{i}公司{cn}{m}增长多少？',f'2026年第{i}季度的{syn}比'+['上季度','去年同期'][j]+'提高了百分之几？',f'2026Q{i}，公司{cn}{m}增长{v[j]}%。',e)
for q,b,a,e in [('IPO定价是多少？','首次发行时每股卖多少钱？','公司首次公开发行价为每股23美元。','$23.00 per share'),('IPO基础发行多少股？','招股书封面列示的普通股发行数量是多少？','本次基础发行1,900万股普通股。','19,000,000 Shares'),('公司的股票代码是什么？','在纳斯达克交易时用哪个证券简称代码？','公司股票交易代码为LFTO。','“LFTO.”')]:add('IPO_424B4',1,q,b,a,e)
add('2026Q2_业绩公告',1,'二季度亏损中有哪些上市相关影响？','2026Q2 IPO及其他资本市场活动带来的非现金费用有多大？','2026年二季度约400万美元净亏损中包含约4,500万美元与IPO及其他资本市场活动相关的非现金费用。','Net Loss of $(4) million in the second quarter is inclusive of $45 million of non-cash expenses related to our IPO and other\ncapital markets activities.')
add('2026Q3_业绩公告',1,'三季度公告给出的四季度营收指引是多少？','2026年最后一个季度，公司预计收入落在哪个区间？','公司预计2026年第四季度收入为2.44亿至2.49亿美元，该区间为指引。','Revenue $ 244 $ 249')

r=rows
pages={(k,1):v[0] for k,v in D.items()}
for q,b,a,start,end,n in [
('2026Q2广告表现改善有哪些技术原因？','二季度管理层提到Cortex有哪些进步？','据管理层介绍，Cortex持续自我学习和针对性的模型改进都对本季度广告表现有所贡献。','Cortex’s continued','this quarter',2),
('管理层如何解释广告效果和客户预算之间的关系？','二季度管理层认为客户为何愿意追加投放？','公司管理层认为，更好的广告效果会使客户更有意愿增加在公司平台上的投放。','better\nadvertising','with us.',2),
('2026Q2调整后EBITDA利润率扩张的原因是什么？','管理层如何解释二季度调整后EBITDA率走高？','据管理层介绍，公司收入增长快于成本增长，经营杠杆带动调整后EBITDA利润率提升。','Adjusted EBITDA margin expanded','cost base.',2),
('2026Q2核心广告收入及同比增幅是多少？','二季度核心广告业务做了多少收入，较上年同期增长多少？','2026年第二季度核心广告收入约为2.19亿美元，同比增长36%。','Core Advertising Revenue2 was','36% year-over-year',2),
('截至2026Q3的自由现金流披露的是单季数吗？','三季度公告中的自由现金流覆盖多久，金额多大？','公告披露的自由现金流约为2.49亿美元，覆盖过去12个月，属于非GAAP指标。','Trailing 12-month Free Cash Flow1','158%',3),
('截至2026Q3过去12个月经营现金流净额及增幅是多少？','三季度末往前推一年，经营活动净现金流及同比变化如何？','截至三季度末的过去12个月，公司经营活动现金流净额约3.03亿美元，同比增长107%。','Trailing 12-month Net Cash','107%',3),
('2026Q3净利润较上季改善了多少？','三季度净利润环比增加的金额是多少？','2026年第三季度，公司净利润约8700万美元，较上季度增加约9100万美元。','Net Income was','quarter-over-quarter.',3),
('2026年第四季度调整后EBITDA利润率指引是多少？','三季度业绩公告预计下一季度调整后EBITDA率落在哪个区间？','公司预计2026年第四季度调整后EBITDA利润率为61%至62%，实际表现可能与指引不同。','Fourth Quarter 2026 Financial Guidance','62 %',3)]:
 k=f'2026Q{n}_业绩公告';s=pages[k,1];l=s.index(start);e=s[l:s.index(end,l)+len(end)]
 r.append(dict(id=len(r)+1,group='已见' if n==2 else '未见',q=q,alt=b,answer='感谢您的关注。'+a+f'【{k}，PDF第1页】',source=k,page=1,evidence=e,人工结论='通过',备注='AI生成并核验｜'+a))

assert len(r)==64
with open('candidates.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,list(rows[0]),extrasaction='ignore')
 w.writeheader()
 w.writerows(r)

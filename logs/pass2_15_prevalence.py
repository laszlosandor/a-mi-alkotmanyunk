import pandas as pd, numpy as np, re
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)
latest = (df[df["c_inforce"]==1].sort_values("year").drop_duplicates("cowcode", keep="last"))
N = latest[latest["year"]>=1990].copy()   # drop 15 defunct terminal-year<1990 systems -> N=200

EU_SCORE = {"Ireland":.751,"Malta":.726,"Austria":.721,"Germany":.711,"Luxembourg":.701,
"Finland":.697,"Slovenia":.678,"Slovak Republic":.671,"Sweden":.668,"Denmark":.661,
"Greece":.651,"Spain":.643,"Portugal":.642,"Poland":.635,"Netherlands":.629,
"Lithuania":.627,"Estonia":.618,"Czech Republic":.616,"Latvia":.597,"Cyprus":.591,
"Croatia":.569,"Romania":.559,"France":.555,"Italy":.547,"Bulgaria":.537,"Belgium":.536}
EU = list(EU_SCORE)
nEU = ["Switzerland","Iceland","Norway","New Zealand","Canada","Australia","United Kingdom",
"South Korea","Costa Rica","Taiwan","Japan","Chile","Mauritius","Israel","Argentina",
"Uruguay","United States","Brazil","South Africa","India"]
cand = ["Serbia","Montenegro","Ukraine","North Macedonia"]
for lab,lst in [("EU",EU),("nEU",nEU),("cand",cand)]:
    miss=[c for c in lst if c not in set(N["country"])]
    assert not miss,(lab,miss)
print("pools OK  N=",len(N)," EU=",len(EU)," nEU=",len(nEU)," cand=",len(cand))
print("HU row year/systid:", N[N.country=="Hungary"][["year","systid"]].values.tolist())

eu = N[N["country"].isin(EU)].copy(); eu["score"]=eu["country"].map(EU_SCORE)
neu= N[N["country"].isin(nEU)]
ca = N[N["country"].isin(cand)]
HU = N[N["country"]=="Hungary"]
TOTW = eu["score"].sum()

def rate(frame,col,vals): return 100*frame[col].isin(vals).sum()/len(frame)
def euw(col,vals):        return 100*eu.loc[eu[col].isin(vals),"score"].sum()/TOTW
def huval(col):
    v=HU[col].iloc[0]
    return "" if pd.isna(v) else (int(v) if float(v).is_integer() else v)
def row(label,col,vals):
    vals=vals if isinstance(vals,(list,set,tuple)) else [vals]
    print(f"| {label} | {rate(N,col,vals):.0f}% | {rate(eu,col,vals):.0f}% | **{euw(col,vals):.0f}%** | {rate(neu,col,vals):.0f}% | {rate(ca,col,vals):.0f}% | {huval(col)} |")
def dist(col, note=""):
    print(f"\n--- distribution {col} (raw/EU/EUw)  {note}  HU={huval(col)} ---")
    rawc=N[col].value_counts(dropna=False)
    for k in sorted([x for x in rawc.index if pd.notna(x)]):
        rc=int(rawc.get(k,0)); ec=int(eu[col].eq(k).sum())
        ew=100*eu.loc[eu[col]==k,"score"].sum()/TOTW
        print(f"   {k:>6}: raw {rc:>3} ({100*rc/len(N):4.0f}%)  EU {ec:>2} ({100*ec/len(eu):4.0f}%)  EUw {ew:4.0f}%")
    print(f"   NaN  : raw {int(N[col].isna().sum())}  EU {int(eu[col].isna().sum())}  nEU {int(neu[col].isna().sum())}  cand {int(ca[col].isna().sum())}")
def eulist(col,vals,lbl):
    vals=vals if isinstance(vals,(list,set,tuple)) else [vals]
    print(f"   {lbl}: ", sorted(eu[eu[col].isin(vals)]["country"].tolist()))

H="| pattern | raw | EU | **EUw** | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|"

print("\n================ 2a. TRANSITIONAL PROVISIONS EXIST (v17 TRANPROV) ================")
print(H)
row("Constitution contains transitional provisions (tranprov=1)","tranprov",1)
dist("tranprov","(1=Yes 2=No 97=UTD)")
eulist("tranprov",1,"tranprov=1 EU adopters")
eulist("tranprov",2,"tranprov=2 (NO) EU")
print("   coded EU denom (1 or 2):", int(eu["tranprov"].isin([1,2]).sum()))
# rate among CODED only (exclude NaN/97) for raw and EU
for fr,lab in [(N,"raw"),(eu,"EU"),(neu,"nEU"),(ca,"cand")]:
    coded=fr[fr["tranprov"].isin([1,2])]
    print(f"   {lab} coded-only tranprov=1 rate: {100*coded['tranprov'].eq(1).mean():.0f}% ({int(coded['tranprov'].eq(1).sum())}/{len(coded)})")

print("\n   --- tranprov_article / tranprov_comments sample (EU=1 adopters) ---")
ex = eu[eu["tranprov"].eq(1)][["country","tranprov_article","tranprov_comments"]]
for _,r in ex.iterrows():
    a=str(r["tranprov_article"]); c=str(r["tranprov_comments"])
    print(f"   {r['country']:16}: art={a[:60] if a!='nan' else '-'} | {c[:90] if c!='nan' else ''}")

print("\n================ HU coded value (sanity) ================")
print("   tranprov =", huval("tranprov"), "| article:", str(HU["tranprov_article"].iloc[0]), "| comment:", str(HU["tranprov_comments"].iloc[0]))

# cross-reference helpers: does tranprov correlate with document recency (founding year)?
print("\n================ tranprov by constitution age (systyear) in EU ================")
if "systyear" in eu.columns:
    for _,r in eu.sort_values("systyear").iterrows():
        print(f"   {r['country']:16} systyear={int(r['systyear']) if pd.notna(r['systyear']) else '?'}  tranprov={int(r['tranprov']) if pd.notna(r['tranprov']) else 'NaN'}")

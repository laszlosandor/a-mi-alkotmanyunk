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
    print(f"   NaN  : raw {int(N[col].isna().sum())}  EU {int(eu[col].isna().sum())}")
def eulist(col,vals,lbl):
    vals=vals if isinstance(vals,(list,set,tuple)) else [vals]
    print(f"   {lbl}: ", sorted(eu[eu[col].isin(vals)]["country"].tolist()))

H="| pattern | raw | EU | **EUw** | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|"

print("\n================ 2a. OMBUDSMAN (Art 83) ================")
print(H)
row("Ombudsman provided for (ombuds=1)","ombuds",1)
dist("ombuds"); eulist("ombuds",1,"ombuds=1 EU adopters"); eulist("ombuds",2,"ombuds=2 (NO) EU")

print("\n================ 2b. HUMAN RIGHTS COMMISSION (Art 83/84) ================")
print(H)
row("Human-rights commission (hr=1)","hr",1)
dist("hr"); eulist("hr",1,"hr=1 EU adopters")

print("\n   --- combined rights-protection body: ombuds=1 OR hr=1 ---")
for fr,lab in [(N,"raw"),(eu,"EU"),(neu,"nEU"),(ca,"cand")]:
    anyb=(fr["ombuds"].eq(1)|fr["hr"].eq(1))
    print(f"   any ombuds|hr [{lab}]: {100*anyb.sum()/len(fr):.0f}% ({anyb.sum()}/{len(fr)})")
print(f"   any ombuds|hr EUw: {100*eu.loc[(eu['ombuds'].eq(1)|eu['hr'].eq(1)),'score'].sum()/TOTW:.0f}%")
print("   HU any:", int((HU['ombuds'].eq(1)|HU['hr'].eq(1)).iloc[0]))

print("\n================ 2c. MEDIA REGULATORY BODY (Art 85) ================")
print(H)
row("Media regulatory body (medcom=1)","medcom",1)
dist("medcom"); eulist("medcom",1,"medcom=1 EU adopters")

print("\n================ 2d. COUNTER-CORRUPTION COMMISSION (hostile-witness / candidate) ================")
print(H)
row("Counter-corruption commission (cc=1)","cc",1)
dist("cc"); eulist("cc",1,"cc=1 EU adopters")

print("\n================ 2e. CENTRAL BANK (Art 81) ================")
print(H)
row("Central-bank provision (bank=1)","bank",1)
row("goal specified (bankgoal in 1,2,3)","bankgoal",[1,2,3])
row("price stability ALONE (bankgoal=1)","bankgoal",1)
row("goal left to law (bankgoal=90)","bankgoal",90)
dist("bank"); dist("bankgoal","(gate bank=1)")
eulist("bank",1,"bank=1 EU adopters"); eulist("bank",2,"bank=2 (NO) EU")

print("\n================ 2f. ADDITIONAL INDEP REG AGENCIES (Art 82 proxy, Art 85) ================")
print(H)
row("Additional indep regulatory agency (exinst=1)","exinst",1)
dist("exinst"); eulist("exinst",1,"exinst=1 EU adopters")

print("\n================ 2g. ELECTORAL OVERSIGHT BODY (Art 75 - owned by topic 09) ================")
print(H)
row("Electoral Commission only (oversght=1)","oversght",1)
row("Electoral Court only (oversght=2)","oversght",2)
row("Both (oversght=3)","oversght",3)
row("Any electoral oversight body (oversght in 1,2,3)","oversght",[1,2,3])
row("Neither (oversght=4)","oversght",4)
dist("oversght")

print("\n================ 2h. RIGHT OF PETITION (Art 23) ================")
print(H)
row("Right of petition (petition=1)","petition",1)
dist("petition"); eulist("petition",1,"petition=1 EU adopters"); eulist("petition",2,"petition=2 (NO) EU")

print("\n================ 2i. LEGISLATIVE INVESTIGATION OF EXECUTIVE (Art 41) ================")
print(H)
row("Legislature may investigate executive (invexe=1)","invexe",1)
dist("invexe","(98=Not Specified)")

print("\n================ 2j. ADJACENT (out-of-scope) convergence refs ================")
print(H)
row("Judicial Council (jc=1) [Art 62, topic 07]","jc",1)
row("Meritocratic civil service (civil=1) [Art 58, topic 06]","civil",1)

print("\n================ EXINST1 free-text: WHAT agencies do EU systems list? ================")
exq = eu[eu["exinst"].eq(1)][["country","exinst1","exinst1_comments","exinst_comments"]]
for _,r in exq.iterrows():
    txt=" | ".join(str(r[c]) for c in ["exinst1","exinst1_comments","exinst_comments"] if pd.notna(r[c]) and str(r[c]).strip() not in ("","nan"))
    print(f"   {r['country']:16}: {txt[:240]}")
print("\n   --- regex categories over exinst1/comments across ALL N (audit/data/media/competition/bank/ombuds) ---")
def cat_search(frame, pat, lbl):
    blob = (frame["exinst1"].fillna("")+" "+frame.get("exinst1_comments",pd.Series([""]*len(frame))).fillna("")+" "+frame["exinst_comments"].fillna("")).str.lower()
    hit = blob.str.contains(pat, regex=True)
    names=sorted(frame.loc[hit & frame["exinst"].eq(1),"country"].tolist())
    eu_names=[n for n in names if n in set(EU)]
    print(f"   {lbl:14} ALL={sum(hit & frame['exinst'].eq(1))}  EU={len(eu_names)} {eu_names}")
for pat,lbl in [(r"audit|comptrol|accounts|rechnungs|cour des comptes|tribunal de cuentas","AUDIT"),
                (r"data protection|personal data|privacy|información|datos","DATA-PROT"),
                (r"media|broadcast|press|comunica|audiovis","MEDIA"),
                (r"competition|antitrust|monopol|concurrence","COMPETITION"),
                (r"central bank|monetary|reserve bank","CBANK"),
                (r"ombuds|defender|protector|mediat|proveedor","OMBUDS-LIKE"),
                (r"human rights","HRIGHTS"),
                (r"corrupt","CORRUPTION")]:
    cat_search(N,pat,lbl)

print("\n================ HU coded values (sanity) ================")
for c in ["ombuds","hr","cc","medcom","bank","bankgoal","exinst","oversght","petition","invexe","jc","civil"]:
    print(f"   {c:10}=", huval(c), " | comment:", (str(HU[c+'_comments'].iloc[0])[:90] if c+'_comments' in HU else 'n/a'))

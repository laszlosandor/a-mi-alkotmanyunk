import pandas as pd, numpy as np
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
    if col not in HU.columns: return "n/a"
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

print("\n############ ARTICLE 4 — STATE SYMBOLS ############")
print(H)
for c,lab in [("terr","Defines territory/borders [TERR]"),("capital","Capital named [CAPITAL]"),
              ("anthem","Anthem [ANTHEM]"),("flag","Flag [FLAG]"),("motto","Motto [MOTTO]")]:
    row(lab,c,1)
for c in ["terr","capital","anthem","flag","motto"]:
    dist(c,"(1=Yes 2=No)")
# composite: how many of flag/anthem/capital does each EU system have?
sym = eu.copy()
sym["nsym"]=sym[["flag","anthem","capital"]].apply(lambda r:sum(1 for x in r if x==1),axis=1)
print("\n--- EU count of {flag,anthem,capital} present ---")
print(sym["nsym"].value_counts().sort_index().to_dict())
print("   HU flag/anthem/capital:", [huval(c) for c in ["flag","anthem","capital"]])
eulist("flag",1,"flag=1 EU"); eulist("flag",2,"flag=2(No) EU")
eulist("capital",1,"capital=1 EU")

print("\n############ ARTICLES 6 & 33 — CITIZENSHIP ############")
print(H)
row("Naturalization provided [NATCIT]","natcit",1)
row("Citizenship expressly irrevocable [CITREV_4]","citrev_4",1)
row("Right to renounce citizenship [CITREN]","citren",1)
row("Deport citizens EXPRESSLY DENIED [CITDEP=2]","citdep",2)
row("Govt MAY deport citizens/residents [CITDEP=1]","citdep",1)
for c in ["nat","natcit","citren","citdep","citrev_1","citrev_2","citrev_3","citrev_4"]:
    dist(c)
eulist("citrev_4",1,"CITREV_4 irrevocable EU")
eulist("citdep",2,"CITDEP=2 (no deport) EU")
eulist("citdep",1,"CITDEP=1 (may deport) EU")

print("\n############ ARTICLE 34 & 35 — FOREIGNERS / ASYLUM ############")
print(H)
row("Asylum/refugee/stateless protection [ASYLUM]","asylum",1)
dist("asylum")
eulist("asylum",1,"asylum=1 EU"); eulist("asylum",2,"asylum=2(No) EU")

print("\n############ ARTICLE 36 — CIVIC DUTIES ############")
print(H)
row("Duty to pay taxes [TAXES]","taxes",1)
row("Duty of military service [MILSERV]","milserv",1)
row("Duty to build society [BUILDSOC]","buildsoc",1)
row("Duty to join a party [PRTYDUTY]","prtyduty",1)
for c in ["taxes","milserv","buildsoc","prtyduty"]:
    dist(c)
eulist("taxes",1,"taxes-duty EU"); eulist("milserv",1,"milserv-duty EU")

print("\n############ ARTICLE 58 — CIVIL SERVICE ############")
print(H)
row("Meritocratic civil-service recruitment [CIVIL]","civil",1)
dist("civil")
eulist("civil",1,"civil=1 EU"); eulist("civil",2,"civil=2(No) EU")

print("\n############ ARTICLE 85 — REGULATORY AUTHORITIES (MEDIA) ############")
print(H)
row("Constitutional media regulator [MEDCOM]","medcom",1)
row("State CAN operate media [GOVMED=2]","govmed",2)
row("Media-market pluralism principle [MEDMARK_3]","medmark_3",1)
for c in ["medcom","govmed"]:
    dist(c)
eulist("medcom",1,"medcom=1 EU")

print("\n############ ARTICLE 86 — ARMED FORCES ############")
print(H)
row("Military/armed forces mentioned [MILITARY]","military",1)
row("Commander-in-chief = Head of State [COMCHIEF=1]","comchief",1)
row("Commander-in-chief = Head of Govt [COMCHIEF=2]","comchief",2)
row("War declared by legislature [WAR_4 or WAR_7]","war_4",1)
row("Conscientious-objection exemption [NOMIL]","nomil",1)
row("Terrorism special mention [TERROR]","terror",1)
for c in ["military","comchief","nomil","terror","war_4","war_7","war_1","warap"]:
    dist(c)
eulist("military",1,"military=1 EU"); eulist("military",2,"military=2(No) EU")
eulist("comchief",1,"comchief=HoS EU")
eulist("nomil",1,"nomil(consc.obj)=1 EU")
eulist("terror",1,"terror=1 EU")

# war declaration: who?  build composite legislature-involved
print("\n--- WAR declaration power (who?) EU counts ---")
for k in range(1,9):
    c=f"war_{k}"
    if c in eu.columns:
        print(f"   war_{k}: EU {int(eu[c].eq(1).sum())}  raw {int(N[c].eq(1).sum())}  HU={huval(c)}")
print("   HU war_*:", {k:huval(f'war_{k}') for k in range(1,9) if f'war_{k}' in HU.columns})

print("\n############ BONUS CONVERGENCE — items NOT in SKELETON misc ############")
print(H)
row("Right to bear arms [ARMS]","arms",1)
row("Census specified [CENSUS]","census",1)
dist("arms")
eulist("arms",1,"arms=1 EU")

import pandas as pd, numpy as np
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)
latest = (df[df["c_inforce"]==1].sort_values("year").drop_duplicates("cowcode", keep="last"))
N = latest[latest["year"]>=1990].copy()

# ---- pools + scores (composite, from research/country-weights.md) ----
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
    assert not miss, (lab,miss)
print("pools OK  N=",len(N)," EU=",len(EU)," nEU=",len(nEU)," cand=",len(cand))

eu = N[N["country"].isin(EU)].copy(); eu["score"]=eu["country"].map(EU_SCORE)
neu= N[N["country"].isin(nEU)]
ca = N[N["country"].isin(cand)]
HU = N[N["country"]=="Hungary"]
TOTW = eu["score"].sum()

def rate(frame, col, vals):
    s = frame[col]
    return 100*s.isin(vals).sum()/len(frame)
def euw(col, vals):
    return 100*eu.loc[eu[col].isin(vals),"score"].sum()/TOTW
def huval(col):
    v = HU[col].iloc[0]
    return "" if pd.isna(v) else (int(v) if float(v).is_integer() else v)

def row(label, col, vals):
    vals = vals if isinstance(vals,(list,set,tuple)) else [vals]
    print(f"| {label} | {rate(N,col,vals):.0f}% | {rate(eu,col,vals):.0f}% | **{euw(col,vals):.0f}%** | {rate(neu,col,vals):.0f}% | {rate(ca,col,vals):.0f}% | {huval(col)} |")

def dist(col):
    print(f"\n--- distribution of {col} (raw N, EU) ---")
    print("  HU =", huval(col))
    rawc = N[col].value_counts(dropna=False).sort_index()
    euc  = eu[col].value_counts(dropna=False).sort_index()
    allk = sorted(set(rawc.index.dropna().tolist()))
    for k in allk:
        rc=int(rawc.get(k,0)); ec=int(euc.get(k,0))
        ew=100*eu.loc[eu[col]==k,"score"].sum()/TOTW
        print(f"   {k:>5}: raw {rc:>3} ({100*rc/len(N):4.0f}%)  EU {ec:>2} ({100*ec/len(eu):4.0f}%)  EUw {ew:4.0f}%")
    print(f"   NaN  : raw {int(N[col].isna().sum())}  EU {int(eu[col].isna().sum())}")

print("\n================ SUFFRAGE / PRINCIPLES ================")
print("| pattern | raw | EU | EUw | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|")
row("Universal adult suffrage claimed (voteun=1)","voteun",1)
row("Secret ballot prescribed (freeelec=1)","freeelec",1)
row("Restrictions on right to vote (voteres=1)","voteres",1)
row("Compulsory voting (compvote=1)","compvote",1)
row("Refers to political parties (part=1)","part",1)
row("Right to form parties (partrght=1)","partrght",1)
dist("votemin")
dist("votelim_5"); 
print("  votelim_3 (must be a man) raw adopters:", N["votelim_3"].eq(1).sum(), "EU:", eu["votelim_3"].eq(1).sum())
print("  votelim_2 (criminal conviction) raw:", N["votelim_2"].eq(1).sum(), "EU:", eu["votelim_2"].eq(1).sum())
print("  votelim_1 (incapacity) raw:", N["votelim_1"].eq(1).sum(), "EU:", eu["votelim_1"].eq(1).sum())

print("\n================ ELECTORAL SYSTEM / TERM (Art 38) ================")
print("| pattern | raw | EU | EUw | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|")
row("First chamber elected by citizens (lhselect_3=1)","lhselect_3",1)
row("Electoral system specified, any (lhelsys in 1,2,3)","lhelsys",[1,2,3])
row("Mixed electoral system specified (lhelsys=2)","lhelsys",2)
row("4-year first-chamber term (lhterm=4)","lhterm",4)
dist("lhelsys")
dist("lhterm")

print("\n================ OVERSIGHT (Art 75) ================")
print("| pattern | raw | EU | EUw | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|")
row("Electoral Commission only (oversght=1)","oversght",1)
row("Electoral Court only (oversght=2)","oversght",2)
row("Both commission & court (oversght=3)","oversght",3)
row("Any electoral oversight body (oversght in 1,2,3)","oversght",[1,2,3])
row("Neither (oversght=4)","oversght",4)
dist("oversght")

print("\n================ REFERENDUM (Art 76) ================")
print("| pattern | raw | EU | EUw | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|")
row("Referendum/plebiscite provided (referen=1)","referen",1)
dist("referen")
# who can propose (multi-select REFERENP_*), among referen=1
print("\n--- REFERENP_* (who can propose), among referen=1; raw count / EU count ---")
for k,lbl in [(1,"Head of State"),(2,"Head of Gov"),(3,"First Chamber"),(4,"Second Chamber"),
              (5,"Both Chambers req"),(6,"Government/Cabinet"),(7,"Judiciary"),(8,"Ombudsman"),
              (9,"Triggered by veto"),(90,"left to law")]:
    col=f"referenp_{k}"
    if col in N.columns:
        print(f"   {lbl:22}: raw {int(N[col].eq(1).sum()):>3}  EU {int(eu[col].eq(1).sum()):>2}")

print("\n================ CITIZENS' INITIATIVE (Art 77) ================")
print("| pattern | raw | EU | EUw | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|")
row("Citizen legislative initiative / referenda from below (initiat=1)","initiat",1)
dist("initiat")
print("\n--- INITIATP_* prerequisites among initiat=1; raw / EU ---")
for k,lbl in [(1,"signatures"),(2,"legislature sponsorship"),(3,"party support"),(90,"left to law")]:
    col=f"initiatp_{k}"
    if col in N.columns:
        print(f"   {lbl:22}: raw {int(N[col].eq(1).sum()):>3}  EU {int(eu[col].eq(1).sum()):>2}")

print("\n================ CANDIDATE-ADDITION CHECKS ================")
print("| pattern | raw | EU | EUw | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|")
row("Public financing of campaigns (camppubf=1)","camppubf",1)
row("Limits on campaign money (electfin=1)","electfin",1)
row("Census specified (census=1)","census",1)
row("Exec & leg elections same day (electsam=1)","electsam",1)
dist("electsch")

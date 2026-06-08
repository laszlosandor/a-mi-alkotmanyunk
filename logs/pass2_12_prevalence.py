import pandas as pd, numpy as np
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)
latest = (df[df["c_inforce"]==1].sort_values("year").drop_duplicates("cowcode", keep="last"))
N = latest[latest["year"]>=1990].copy()

# ---- pools + composite scores (research/country-weights.md) ----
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

eu = N[N["country"].isin(EU)].copy(); eu["score"]=eu["country"].map(EU_SCORE)
neu= N[N["country"].isin(nEU)]
ca = N[N["country"].isin(cand)]
HU = N[N["country"]=="Hungary"]
TOTW = eu["score"].sum()

def rate(frame,col,vals):
    return 100*frame[col].isin(vals).sum()/len(frame)
def euw(col,vals):
    return 100*eu.loc[eu[col].isin(vals),"score"].sum()/TOTW
def huval(col):
    v=HU[col].iloc[0]
    return "" if pd.isna(v) else (int(v) if float(v).is_integer() else v)
def row(label,col,vals):
    vals=vals if isinstance(vals,(list,set,tuple)) else [vals]
    print(f"| {label} | {rate(N,col,vals):.0f}% | {rate(eu,col,vals):.0f}% | **{euw(col,vals):.0f}%** | {rate(neu,col,vals):.0f}% | {rate(ca,col,vals):.0f}% | {huval(col)} |")
def dist(col, asked_note=""):
    print(f"\n--- distribution of {col} (raw N / EU / EUw) {asked_note}  HU={huval(col)} ---")
    rawc=N[col].value_counts(dropna=False)
    for k in sorted([x for x in rawc.index if pd.notna(x)]):
        rc=int(rawc.get(k,0)); ec=int(eu[col].eq(k).sum())
        ew=100*eu.loc[eu[col]==k,"score"].sum()/TOTW
        print(f"   {k:>6}: raw {rc:>3} ({100*rc/len(N):4.0f}%)   EU {ec:>2} ({100*ec/len(eu):4.0f}%)   EUw {ew:4.0f}%")
    print(f"   NaN  : raw {int(N[col].isna().sum())}   EU {int(eu[col].isna().sum())}")
def eulist(col,vals,lbl):
    vals=vals if isinstance(vals,(list,set,tuple)) else [vals]
    print(f"   {lbl}: ", sorted(eu[eu[col].isin(vals)]["country"].tolist()))

H="| pattern | raw | EU | **EUw** | nEU | cand | HU |\n|---|--:|--:|--:|--:|--:|--|"

print("\n================ 2a. GENERAL INTERNATIONAL LAW (Art 91) ================")
print(H)
row("Has any international-law provision (intlaw=1)","intlaw",1)
row("Refers to customary intl law / law of nations (custlaw=1)","custlaw",1)
row("Customary law directly binding (custlaw2=1)","custlaw2",1)
row("Customary law directly binding & superior to ord. law (custlaw2=2)","custlaw2",2)
row("Customary law directly binding (any) (custlaw2 in 1,2)","custlaw2",[1,2])
row("Customary law requires incorporation (custlaw2=3)","custlaw2",3)
dist("intlaw")
dist("custlaw")
dist("custlaw2","(asked only if custlaw=1; 99=NA)")
eulist("custlaw",1,"custlaw=1 EU adopters")
eulist("custlaw2",[1,2],"custlaw2 in {1,2} (directly binding) EU")
eulist("custlaw2",2,"custlaw2=2 (binding+superior) EU")
eulist("intlaw",2,"intlaw=2 (NO intl-law provision) EU")

print("\n================ 2b. TREATIES: existence & status (Art 92) ================")
print(H)
row("Mentions international treaties (treat=1)","treat",1)
row("Treaties superior to ordinary legislation (treatst=1)","treatst",1)
row("Treaties equal to ordinary legislation (treatst=3)","treatst",3)
row("Treaties inferior (treatst=2)","treatst",2)
row("Treaty rank specified at all (treatst in 1,2,3)","treatst",[1,2,3])
dist("treat")
dist("treatst","(asked only if treat=1; 98=Not Specified,99=NA)")
eulist("treatst",1,"treatst=1 (treaties superior) EU")
eulist("treatst",3,"treatst=3 (equal) EU")
eulist("treatst",[2,98],"treatst in {2,98} (inferior/not-specified) EU")
eulist("treat",2,"treat=2 (no treaty mention) EU")

print("\n================ 2c. INTERNATIONAL ORGANIZATIONS / EU proxy (Art 93,94) ================")
print(H)
row("Has international-organizations provision (intorgs=1)","intorgs",1)
dist("intorgs")
eulist("intorgs",2,"intorgs=2 (NO int-orgs provision) EU")
eulist("intorgs",1,"intorgs=1 EU")

print("\n================ 2d. TREATY-MAKING MACHINERY (Art 44) ================")
print(H)
row("HoS is state's foreign-affairs representative (headforn=1)","headforn",1)
row("Treaties initiated by HoS (treatini_1=1)","treatini_1",1)
row("Treaties initiated by Govt/Cabinet (treatini_3=1)","treatini_3",1)
row("Treaties approved by First Chamber (treatap_4=1)","treatap_4",1)
row("Treaties approved by Both Chambers req. (treatap_6=1)","treatap_6",1)
row("Treaties approved by Govt/Cabinet (treatap_3=1)","treatap_3",1)
row("Treaties approved by HoS (treatap_1=1)","treatap_1",1)
row("Treaties approved by any legislative chamber (treatap_4|_5|_6)","treatap_4",1)  # placeholder; combo below
row("Treaties reviewable for constitutionality (treatrvw=1)","treatrvw",1)
dist("headforn","(98=Not Specified)")
dist("treatrvw","(asked only if treat=1; 98=Not Specified,99=NA)")
# combined: any legislative approval of treaties
for fr,lab in [(N,"raw"),(eu,"EU"),(neu,"nEU"),(ca,"cand")]:
    anyleg = (fr["treatap_4"].eq(1)|fr["treatap_5"].eq(1)|fr["treatap_6"].eq(1))
    print(f"   any legislative chamber approves treaties [{lab}]: {100*anyleg.sum()/len(fr):.0f}% ({anyleg.sum()}/{len(fr)})")
anyleg_euw = 100*eu.loc[(eu["treatap_4"].eq(1)|eu["treatap_5"].eq(1)|eu["treatap_6"].eq(1)),"score"].sum()/TOTW
print(f"   any legislative chamber approves treaties EUw: {anyleg_euw:.0f}%")
print("   HU any-legislative-approval:", int((HU["treatap_4"].eq(1)|HU["treatap_5"].eq(1)|HU["treatap_6"].eq(1)).iloc[0]))
eulist("treatap_4",1,"treatap_4 (First Chamber approves) EU")
eulist("treatap_6",1,"treatap_6 (Both Chambers req) EU")
eulist("treatrvw",1,"treatrvw=1 (treaty constit. review) EU")
eulist("headforn",1,"headforn=1 (HoS foreign rep) EU")
print("   headforn EU distribution:")
for k in [1,2,3,4]:
    print(f"     headforn={k}:", sorted(eu[eu['headforn']==k]['country'].tolist()))

print("\n================ HU trajectory across systems (1949 vs 2011) ================")
hu_all = df[df["country"]=="Hungary"].sort_values("year")
for v in ["intlaw","custlaw","custlaw2","intorgs","headforn","treat","treatrvw","treatst","treatini_1","treatap_3","treatap_4"]:
    seq = hu_all[["year",v]].dropna().values.tolist()
    # collapse consecutive identical
    comp=[]
    for y,val in seq:
        if not comp or comp[-1][1]!=val: comp.append((int(y),val))
    print(f"   {v:11}:", [(y,int(val) if float(val).is_integer() else val) for y,val in comp])

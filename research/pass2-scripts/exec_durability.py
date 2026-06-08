import pandas as pd, numpy as np
# peers
EUW = {"Ireland":0.751,"Malta":0.726,"Austria":0.721,"Germany":0.711,"Luxembourg":0.701,
"Finland":0.697,"Slovenia":0.678,"Slovak Republic":0.671,"Sweden":0.668,"Denmark":0.661,
"Greece":0.651,"Spain":0.643,"Portugal":0.642,"Poland":0.635,"Netherlands":0.629,
"Lithuania":0.627,"Estonia":0.618,"Czech Republic":0.616,"Latvia":0.597,"Cyprus":0.591,
"Croatia":0.569,"Romania":0.559,"France":0.555,"Italy":0.547,"Bulgaria":0.537,"Belgium":0.536}
NEU=["Switzerland","Iceland","Norway","New Zealand","Canada","Australia","United Kingdom","South Korea","Costa Rica","Taiwan","Japan","Chile","Mauritius","Israel","Argentina","Uruguay","United States","Brazil","South Africa","India"]
CAND=["Serbia","Montenegro","Ukraine","North Macedonia"]
PEERS=set(EUW)|set(NEU)|set(CAND)

BIN = ["hosdiss","hospard","hosdec","legapp","hogdiss","hogdcond_1","cabinet","military",
       "civil","illadmin","depexec","invexe","intexec","hosadiss_8","override"]
# categorical "adopt set" variables handled separately
CATVARS = ["hoselect","hosterml","hossucc","hogelect","comchief","cabcoll","hosimm"]
ADOPT = {  # value(s) that count as "adopted" for binary-style durability
 "hosdiss":{1},"hospard":{1},"hosdec":{1},"legapp":{1},"hogdiss":{1},"hogdcond_1":{1},
 "cabinet":{1},"military":{1},"civil":{1},"illadmin":{1},"depexec":{1},"invexe":{1},
 "intexec":{1,2,3},"hosadiss_8":{1},"override":{1},
 "comchief1":{1},"hosimmany":{1,2},"legdiss1":{1},"hoshere":{1}}
DENY = {  # value(s) that count as explicit "deny"
 "hosdiss":{2},"hospard":{2},"hosdec":{2},"legapp":{5},"hogdiss":{2},"hogdcond_1":{0,2,3,4,5},
 "cabinet":{2},"military":{2},"civil":{2},"illadmin":{2},"depexec":{2},"invexe":{2},
 "intexec":{4},"hosadiss_8":{0},"override":{2},
 "comchief1":{2,96},"hosimmany":{3},"legdiss1":{96,98},"hoshere":{2,3}}

RESID={0,90,96,97,98,99}  # generic residual (per-var overrides below for checkbox 0/1 vars)
cols=["country","cowcode","year","systid"]+list(set(BIN+CATVARS+["legdiss","hoselect"]))
df=pd.read_csv("data/characteristics/ccpcnc_v5.csv",usecols=cols,low_memory=False)
df=df.sort_values(["cowcode","year"])
inforce=pd.read_csv("data/characteristics/ccpcnc_v5.csv",usecols=["cowcode","country","year","c_inforce","systid"],low_memory=False)
latest=inforce[inforce.c_inforce==1].sort_values("year").drop_duplicates("cowcode",keep="last")
latest=latest[latest.year>=1990]
cur_sys=dict(zip(latest.cowcode,latest.systid))   # current in-force systid per country
c2name=dict(zip(df.cowcode,df.country))

def walk(col, adopt, deny, resid=RESID):
    """Return list of transitions: (cowcode,country,year,kind,within_current_system)."""
    out=[]
    for cc,g in df.groupby("cowcode"):
        seq=[(int(r.year),r[col],r.systid) for _,r in g.iterrows()]
        prev=None
        for yr,val,sysid in seq:
            if pd.isna(val): continue
            v=int(val) if float(val).is_integer() else val
            if v in resid and v not in adopt and v not in deny:  # skip residual
                continue
            state = 'A' if v in adopt else ('D' if v in deny else None)
            if state is None: continue
            if prev is not None and prev!=state:
                kind=f"{prev}->{state}"
                within = (cur_sys.get(cc)==sysid)
                out.append((cc,c2name.get(cc,cc),yr,kind,within))
            prev=state
    return out

def summarize(name,col,adopt,deny,resid=RESID):
    tr=walk(col,adopt,deny,resid)
    inforce_adopters = latest.merge(df[["cowcode","year",col]],on=["cowcode","year"],how="left")
    n_adopt=(inforce_adopters[col].isin(adopt)).sum()
    within=[t for t in tr if t[4]]
    within_mod=[t for t in within if t[2]>=1990]
    removals_AtoD_mod_peer=[t for t in within_mod if t[3]=='A->D' and t[1] in PEERS]
    # post-1990 net additions across ALL systems (gross adds minus drops) counting new-system adoptions
    adds=sum(1 for t in tr if t[2]>=1990 and t[3]=='D->A')
    drops=sum(1 for t in tr if t[2]>=1990 and t[3]=='A->D')
    print(f"\n## {name} [{col}] adopt={adopt} deny={deny}")
    print(f"   in-force adopters={n_adopt} | within-system transitions={len(within)} (modern {len(within_mod)}) | all-time transitions={len(tr)}")
    print(f"   post-1990 across all systems: +{adds} adopt / -{drops} drop  (net {adds-drops})")
    print(f"   MODERN within-system A->D removals among PEERS: {[(t[1],t[2]) for t in removals_AtoD_mod_peer]}")
    # also show all modern within-system A->D (any country)
    allmodrem=[(t[1],t[2]) for t in within_mod if t[3]=='A->D']
    print(f"   MODERN within-system A->D removals (ALL): {allmodrem}")
    return tr

print("="*70,"\nBINARY-STYLE DURABILITY\n","="*70)
for v in BIN:
    summarize(v,v,ADOPT[v],DENY[v])
summarize("comchief=HoS","comchief",ADOPT["comchief1"],DENY["comchief1"],resid={0,97,98,99})
summarize("hos immunity any","hosimm",ADOPT["hosimmany"],DENY["hosimmany"])
summarize("legdiss=HoS","legdiss",ADOPT["legdiss1"],DENY["legdiss1"])

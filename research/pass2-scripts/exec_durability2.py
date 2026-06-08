import pandas as pd, numpy as np
EUW = {"Ireland":0.751,"Malta":0.726,"Austria":0.721,"Germany":0.711,"Luxembourg":0.701,
"Finland":0.697,"Slovenia":0.678,"Slovak Republic":0.671,"Sweden":0.668,"Denmark":0.661,
"Greece":0.651,"Spain":0.643,"Portugal":0.642,"Poland":0.635,"Netherlands":0.629,
"Lithuania":0.627,"Estonia":0.618,"Czech Republic":0.616,"Latvia":0.597,"Cyprus":0.591,
"Croatia":0.569,"Romania":0.559,"France":0.555,"Italy":0.547,"Bulgaria":0.537,"Belgium":0.536}
NEU=["Switzerland","Iceland","Norway","New Zealand","Canada","Australia","United Kingdom","South Korea","Costa Rica","Taiwan","Japan","Chile","Mauritius","Israel","Argentina","Uruguay","United States","Brazil","South Africa","India"]
CAND=["Serbia","Montenegro","Ukraine","North Macedonia"]
PEERS=set(EUW)|set(NEU)|set(CAND)

allcols=["hosdiss","hospard","hosdec","legapp","hogdiss","hogdcond_1","cabinet","military",
 "civil","illadmin","depexec","invexe","intexec","hosadiss_8","override","comchief","hosimm","legdiss",
 "hoselect","hosterml","hossucc","hogelect","cabcoll"]
cols=["country","cowcode","year","systid"]+allcols
df=pd.read_csv("data/characteristics/ccpcnc_v5.csv",usecols=cols,low_memory=False).sort_values(["cowcode","year"])
inforce=pd.read_csv("data/characteristics/ccpcnc_v5.csv",usecols=["cowcode","country","year","c_inforce","systid"],low_memory=False)
latest=inforce[inforce.c_inforce==1].sort_values("year").drop_duplicates("cowcode",keep="last")
latest=latest[latest.year>=1990]
cur_sys=dict(zip(latest.cowcode,latest.systid))
c2name=dict(zip(df.cowcode,df.country))
RESID={0,90,96,97,98,99}

def walk(col,adopt,deny,resid=RESID):
    """transitions with TRUE within-system test: prev & cur rows share current systid."""
    out=[]
    for cc,g in df.groupby("cowcode"):
        rows=[(int(r.year),r[col],r.systid) for _,r in g.iterrows()]
        prev=None; prev_sys=None
        for yr,val,sysid in rows:
            if pd.isna(val): continue
            v=int(val) if float(val).is_integer() else val
            if v in resid and v not in adopt and v not in deny: continue
            state='A' if v in adopt else ('D' if v in deny else None)
            if state is None: continue
            if prev is not None and prev!=state:
                truly_within = (cur_sys.get(cc)==sysid) and (cur_sys.get(cc)==prev_sys)
                out.append((cc,c2name.get(cc,cc),yr,f"{prev}->{state}",truly_within))
            prev=state; prev_sys=sysid
    return out

def summ(name,col,adopt,deny,resid=RESID):
    tr=walk(col,adopt,deny,resid)
    n_adopt=latest.merge(df[["cowcode","year",col]],on=["cowcode","year"],how="left")[col].isin(adopt).sum()
    win=[t for t in tr if t[4]]
    winmod=[t for t in win if t[2]>=1990]
    rem_peer=[(t[1],t[2]) for t in winmod if t[3]=='A->D' and t[1] in PEERS]
    rem_all=[(t[1],t[2]) for t in winmod if t[3]=='A->D']
    adds=sum(1 for t in tr if t[2]>=1990 and t[3]=='D->A')
    drops=sum(1 for t in tr if t[2]>=1990 and t[3]=='A->D')
    print(f"## {name} [{col}]  in-force adopters={n_adopt}")
    print(f"   TRUE within-system transitions={len(win)} (modern {len(winmod)}); post-1990 all-systems +{adds}/-{drops} net {adds-drops}")
    print(f"   modern within-system A->D PEER removals: {rem_peer}")
    print(f"   modern within-system A->D ALL removals:  {rem_all}")

ADOPT=dict(hosdiss={1},hospard={1},hosdec={1},legapp={1},hogdiss={1},hogdcond_1={1},cabinet={1},
 military={1},civil={1},illadmin={1},depexec={1},invexe={1},intexec={1,2,3},hosadiss_8={1},override={1})
DENY=dict(hosdiss={2},hospard={2},hosdec={2},legapp={5},hogdiss={2},hogdcond_1={0,2,3,4,5},cabinet={2},
 military={2},civil={2},illadmin={2},depexec={2},invexe={2},intexec={4},hosadiss_8={0},override={2})
for v in ADOPT: summ(v,v,ADOPT[v],DENY[v])
summ("comchief=HoS","comchief",{1},{2,96},resid={0,97,98,99})
summ("hosimm any","hosimm",{1,2},{3})
summ("legdiss=HoS","legdiss",{1},{96,98})

print("\n\n=========== DIRECTIONAL SWITCHES (categorical) ===========")
def directional(col, resid=RESID, label=""):
    print(f"\n## {col} {label}")
    moves=[]
    for cc,g in df.groupby("cowcode"):
        rows=[(int(r.year),r[col],r.systid) for _,r in g.iterrows()]
        prev=None; prevsys=None
        for yr,val,sysid in rows:
            if pd.isna(val): continue
            v=int(val) if float(val).is_integer() else val
            if v in resid: continue
            if prev is not None and prev!=v:
                within=(cur_sys.get(cc)==sysid) and (cur_sys.get(cc)==prevsys)
                moves.append((c2name.get(cc,cc),yr,prev,v,within))
            prev=v; prevsys=sysid
    allm=[m for m in moves if m[1]>=1990]
    peerm=[m for m in allm if m[0] in PEERS]
    peer_within=[m for m in peerm if m[4]]
    print(f"   post-1990 moves: all={len(allm)} peer={len(peerm)} peer-within-system={len(peer_within)}")
    print(f"   peer post-1990 moves (country,yr,from->to,within): {[(m[0],m[1],f'{m[2]}->{m[3]}',m[4]) for m in peerm]}")

directional("hoselect", label="(1 hered/2 direct/3 indirect)")
directional("hosterml", label="(1 one/2 two-total/3 nonsucc/4 two-succ/5 none)")
directional("hossucc",  label="(1 normal/2 legis/3 jud/4 line)")
directional("hogelect", label="(2 citizens/3 elite/4 appointed)")
directional("comchief", label="(1 HoS/2 HoG/96 other)")
directional("cabcoll",  label="(1 indiv/2 coll/3 either/4 coll-exc-HoG)")

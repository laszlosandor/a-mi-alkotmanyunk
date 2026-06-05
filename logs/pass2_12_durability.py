import pandas as pd, numpy as np
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)

EU = ["Ireland","Malta","Austria","Germany","Luxembourg","Finland","Slovenia","Slovak Republic",
"Sweden","Denmark","Greece","Spain","Portugal","Poland","Netherlands","Lithuania","Estonia",
"Czech Republic","Latvia","Cyprus","Croatia","Romania","France","Italy","Bulgaria","Belgium"]
nEU = ["Switzerland","Iceland","Norway","New Zealand","Canada","Australia","United Kingdom",
"South Korea","Costa Rica","Taiwan","Japan","Chile","Mauritius","Israel","Argentina",
"Uruguay","United States","Brazil","South Africa","India"]
cand = ["Serbia","Montenegro","Ukraine","North Macedonia"]
PEERS=set(EU+nEU+cand); EUS=set(EU)

latest=(df[df["c_inforce"]==1].sort_values("year").drop_duplicates("cowcode",keep="last"))
cur_sys=latest.set_index("cowcode")["systid"].to_dict()

def walk(col,adopt,deny):
    out=[]
    d=df[["cowcode","country","year","systid",col]].dropna(subset=[col])
    for cc,g in d.groupby("cowcode"):
        g=g.sort_values("year"); prev=None
        for _,r in g.iterrows():
            v=r[col]
            if v in (96,97,98,99): continue
            if prev is None: prev=(r["year"],v,r["systid"]); continue
            if v!=prev[1]:
                y0,v0,s0=prev; y1,v1,s1=r["year"],v,r["systid"]; kind=None
                if v0 in adopt and v1 in deny: kind="repeal"
                elif v0 in deny and v1 in adopt: kind="adopt"
                if kind:
                    within=(s0==s1==cur_sys.get(cc))
                    out.append((cc,r["country"],int(y0),v0,int(y1),v1,kind,within,r["country"] in PEERS,r["country"] in EUS))
                prev=(r["year"],v,r["systid"])
    return out

def summarize(col,adopt,deny,label):
    tr=walk(col,adopt,deny)
    rep=[t for t in tr if t[6]=="repeal"]; ado=[t for t in tr if t[6]=="adopt"]
    rep90=[t for t in rep if t[4]>=1990]; ado90=[t for t in ado if t[4]>=1990]
    win_rep=[t for t in rep if t[7]]
    win_rep_modern_peer=[t for t in win_rep if t[4]>=1990 and t[8]]
    # genuine current peer repeal: within-current-system, peer, and current in-force value is the denied value
    cur_val={cc:v for cc,v in latest.set_index("cowcode")[col].items()}
    genuine=[t for t in win_rep if t[8] and cur_val.get(t[0]) in deny]
    eu_win_rep=[t for t in win_rep if t[9]]
    print(f"\n### {label}  [{col}] adopt={adopt} deny={deny}")
    print(f"   all-time: adopts {len(ado)}, repeals {len(rep)}, net {len(ado)-len(rep)}")
    print(f"   post-1990: adopts {len(ado90)}, repeals {len(rep90)}, net {len(ado90)-len(rep90)}")
    print(f"   within-current-system repeals (all): {len(win_rep)}  | EU within-system repeals: {len(eu_win_rep)}")
    for t in win_rep:
        print(f"      Wrepeal {t[1]} {t[2]}({int(t[3])})->{t[4]}({int(t[5])}) peer={t[8]} EU={t[9]}")
    print(f"   >>> MODERN(>=1990) WITHIN-SYSTEM PEER repeals: {len(win_rep_modern_peer)}")
    for t in win_rep_modern_peer:
        print(f"      *** {t[1]} {t[2]}->{t[4]}  (cur={cur_val.get(t[0])})")
    print(f"   >>> GENUINE current peer repeals (cur value still denied): {len(genuine)} -> "+", ".join(sorted({t[1] for t in genuine})))
    peer_rep=[t for t in rep if t[8]]
    print(f"   peer repeals total (incl regime-replacement): {len(peer_rep)} -> "+", ".join(sorted({t[1] for t in peer_rep})))

summarize("intlaw",{1},{2},"Any international-law provision (Art 91)")
summarize("custlaw",{1},{2},"Refers to customary intl law (Art 91)")
summarize("custlaw2",{1,2},{3},"Customary law directly binding vs requires incorporation (Art 91)")
summarize("custlaw2",{2},{1},"Customary law SUPERIOR vs merely directly binding (Art 91)")
summarize("intorgs",{1},{2},"International-organizations provision (Art 93/94 proxy)")
summarize("treat",{1},{2},"Mentions international treaties (Art 92/44)")
summarize("treatst",{1},{2,3},"Treaties SUPERIOR vs equal/inferior (Art 92)")
summarize("treatrvw",{1},{2},"Treaties reviewable for constitutionality (Art 44/CC)")
summarize("treatap_4",{1},{0},"Treaties approved by First Chamber (Art 44)")
summarize("treatini_1",{1},{0},"Treaties initiated by Head of State (Art 44)")
summarize("headforn",{1},{2,3,4},"Head of State is foreign-affairs representative (Art 44)")

# EU adopter trend: how many EU members coded intorgs=1 by decade (spread of the EU/int-org clause)
print("\n\n================ intorgs adoption timing in EU systems ================")
for cc,g in df[df["country"].isin(EU)].groupby("cowcode"):
    g=g.sort_values("year"); seq=[(int(y),int(v)) for y,v in g[["year","intorgs"]].dropna().values if v in (1,2)]
    comp=[]
    for y,v in seq:
        if not comp or comp[-1][1]!=v: comp.append((y,v))
    nm=g["country"].iloc[0]
    print(f"   {nm:16}:", comp)

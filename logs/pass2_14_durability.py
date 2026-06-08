import pandas as pd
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
    out=[]; d=df[["cowcode","country","year","systid",col]].dropna(subset=[col])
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
    cur_val={cc:v for cc,v in latest.set_index("cowcode")[col].items()}
    genuine=[t for t in win_rep if t[8] and cur_val.get(t[0]) in deny]
    eu_win_rep=[t for t in win_rep if t[9]]
    print(f"\n### {label}  [{col}] adopt={adopt} deny={deny}")
    print(f"   all-time: adopts {len(ado)}, repeals {len(rep)}, net {len(ado)-len(rep)}")
    print(f"   post-1990: adopts {len(ado90)}, repeals {len(rep90)}, net {len(ado90)-len(rep90)}")
    print(f"   within-current-system repeals (all): {len(win_rep)}  | EU within-system repeals: {len(eu_win_rep)}")
    for t in win_rep:
        print(f"      Wrepeal {t[1]} {t[2]}({int(t[3])})->{t[4]}({int(t[5])}) peer={t[8]} EU={t[9]} cur={cur_val.get(t[0])}")
    print(f"   >>> MODERN(>=1990) WITHIN-SYSTEM PEER repeals: {len(win_rep_modern_peer)}")
    for t in win_rep_modern_peer:
        print(f"      *** {t[1]} {t[2]}->{t[4]}  (cur={cur_val.get(t[0])})")
    print(f"   >>> GENUINE current peer repeals (cur still denied): {len(genuine)} -> "+", ".join(sorted({t[1] for t in genuine})))
    peer_rep=[t for t in rep if t[8]]
    print(f"   peer repeals total (incl regime-replacement): {len(peer_rep)} -> "+", ".join(sorted({t[1] for t in peer_rep})))

summarize("ombuds",{1},{2},"Ombudsman (Art 83)")
summarize("hr",{1},{2},"Human-rights commission (Art 83/84)")
summarize("cc",{1},{2},"Counter-corruption commission (hostile-witness)")
summarize("medcom",{1},{2},"Media regulatory body (Art 85)")
summarize("bank",{1},{2},"Central-bank clause (Art 81)")
summarize("exinst",{1},{2},"Additional indep regulatory agency (Art 82/85)")
summarize("oversght",{1,2,3},{4},"Any electoral oversight body (Art 75)")
summarize("petition",{1},{2},"Right of petition (Art 23)")
summarize("invexe",{1},{2},"Legislature may investigate executive (Art 41)")

print("\n\n================ ombuds adoption timing in EU systems ================")
for cc,g in df[df["country"].isin(EU)].groupby("cowcode"):
    g=g.sort_values("year"); seq=[(int(y),int(v)) for y,v in g[["year","ombuds"]].dropna().values if v in (1,2)]
    comp=[]
    for y,v in seq:
        if not comp or comp[-1][1]!=v: comp.append((y,v))
    print(f"   {g['country'].iloc[0]:16}:", comp)

print("\n================ HU trajectory across systems ================")
hu=df[df["country"]=="Hungary"].sort_values("year")
for v in ["ombuds","hr","cc","medcom","bank","bankgoal","exinst","oversght","petition","invexe"]:
    seq=hu[["year",v]].dropna().values.tolist(); comp=[]
    for y,val in seq:
        if not comp or comp[-1][1]!=val: comp.append((int(y), int(val) if float(val).is_integer() else val))
    print(f"   {v:10}:", comp)

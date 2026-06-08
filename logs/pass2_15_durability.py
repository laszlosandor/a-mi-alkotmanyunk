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
    # adopt timeline for EU
    print("   EU within-system adopts (2->1):", sorted({t[1] for t in ado if t[7] and t[9]}))
    return tr

tr = summarize("tranprov",{1},{2},"Transitional provisions exist (Arts 97-100)")

print("\n\n================ tranprov full trajectory in EU systems (across systids) ================")
for cc,g in df[df["country"].isin(EU)].groupby("cowcode"):
    g=g.sort_values("year"); seq=[(int(y),int(v)) for y,v in g[["year","tranprov"]].dropna().values if v in (1,2)]
    comp=[]
    for y,v in seq:
        if not comp or comp[-1][1]!=v: comp.append((y,v))
    print(f"   {g['country'].iloc[0]:16}:", comp)

print("\n================ HU tranprov trajectory across systems ================")
hu=df[df["country"]=="Hungary"].sort_values("year")
seq=[(int(y),int(v)) for y,v in hu[["year","tranprov"]].dropna().values if v in (1,2)]
comp=[]
for y,v in seq:
    if not comp or comp[-1][1]!=v: comp.append((y,v))
print("   tranprov:", comp)
print("   systid breaks:", [(int(y),int(s)) for y,s in hu[["year","systid"]].dropna().drop_duplicates("systid").values])

# ============ CHRONOLOGY base rates: replacement / interim / amendment ============
print("\n\n================ CHRONOLOGY base rates (ccpcce_v6) ================")
c = pd.read_csv("data/chronology/ccpcce_v6.csv")
print("evnttype totals:\n", c["evnttype"].value_counts())
new = c[c["evnttype"]=="new"]
interim = c[c["evnttype"]=="interim"]
print(f"\n'new' (replacement) events: total {len(new)}, post-1990 {len(new[new.year>=1990])}, distinct systems {new['systid'].nunique()}")
print(f"'interim' (explicitly temporary) events: total {len(interim)}, post-1990 {len(interim[interim.year>=1990])}, distinct countries {interim['country'].nunique()}")
print("   interim countries (post-1945):", sorted(interim[interim.year>=1945]["country"].unique().tolist()))
print("   interim countries that are PEERS:", sorted(set(interim["country"]).intersection(PEERS)))

# Of the 200 in-force systems, how many trace to a 'new' replacement event (vs first-ever founding)?
inforce_cc = set(latest[latest.year>=1990]["cowcode"])
print(f"\nIn-force systems N=200: how many have a 'new' replacement event in their history?")
hist_new = c[(c["evnttype"]=="new")].groupby("cowcode").size()
n_with_new = sum(1 for cc in inforce_cc if cc in hist_new.index)
print(f"   {n_with_new}/200 in-force countries have >=1 'new' replacement event since 1789 (rest = single continuous founding).")
# EU specifically
eu_cc = set(latest[latest.country.isin(EU)]["cowcode"])
print(f"   EU: {sum(1 for cc in eu_cc if cc in hist_new.index)}/26 have >=1 'new' replacement event.")

# Amendment-event accretion: which EU systems amend most (Austria-style transitional accretion pressure)?
print("\n================ amendment-event counts by EU system (current systid only) ================")
cur_sysids = {cc:cur_sys[cc] for cc in eu_cc}
amend = c[c["evnttype"]=="amendment"]
rows=[]
for cc in eu_cc:
    sysid=cur_sysids[cc]
    cname=latest[latest.cowcode==cc]["country"].iloc[0]
    n_am = len(amend[(amend.cowcode==cc)&(amend.systid==sysid)])
    syyr = latest[latest.cowcode==cc]["systyear"].iloc[0] if "systyear" in latest.columns else None
    rows.append((cname,int(syyr) if pd.notna(syyr) else None,n_am))
for cname,syyr,n_am in sorted(rows,key=lambda x:-x[2]):
    print(f"   {cname:16} since {syyr}: {n_am} amendment events")

# Hungary
hu_cc = latest[latest.country=="Hungary"]["cowcode"].iloc[0]
print(f"\nHU systids in chronology:", sorted(c[c.cowcode==hu_cc]["systid"].dropna().unique().tolist()))
print("HU events:", c[c.cowcode==hu_cc].groupby("evnttype").size().to_dict())

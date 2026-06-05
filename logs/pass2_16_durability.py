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
            if v in (90,96,97,98,99): continue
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
    cur_val={cc:v for cc,v in latest.set_index("cowcode")[col].items()}
    genuine=[t for t in win_rep if t[8] and cur_val.get(t[0]) in deny]      # peer, current val still denied
    eu_within_rep=[t for t in win_rep if t[9] and cur_val.get(t[0]) in deny]
    print(f"\n### {label}  [{col}] adopt={adopt} deny={deny}")
    print(f"   all-time: adopts {len(ado)}, repeals {len(rep)}, net {len(ado)-len(rep)}")
    print(f"   post-1990: adopts {len(ado90)}, repeals {len(rep90)}, net {len(ado90)-len(rep90)}")
    print(f"   within-current-system repeals (all): {len(win_rep)}")
    print(f"   GENUINE current PEER repeals (cur still denied): {len(genuine)} -> "+", ".join(sorted({t[1] for t in genuine})))
    print(f"   of which EU: {len(eu_within_rep)} -> "+", ".join(sorted({t[1] for t in eu_within_rep})))
    peer_rep=[t for t in rep if t[8]]
    print(f"   peer repeals total (incl regime-replacement across systid): {len(peer_rep)} -> "+", ".join(sorted({t[1] for t in peer_rep})))
    peer_ado=[t for t in ado if t[8]]
    print(f"   peer adopts total: {len(peer_ado)} -> "+", ".join(sorted({t[1] for t in peer_ado})))
    return tr

# 1=Yes/2=No binaries: adopt={1}, deny={2}
for col,label in [
    ("flag","FLAG (Art 4)"),("anthem","ANTHEM (Art 4)"),("capital","CAPITAL (Art 4)"),
    ("motto","MOTTO (Art 4)"),("terr","TERR borders (Art 4)"),
    ("natcit","NATCIT naturalization (Art 33)"),
    ("asylum","ASYLUM (Art 35)"),
    ("taxes","TAXES duty (Art 36)"),("milserv","MILSERV duty (Art 36)"),
    ("buildsoc","BUILDSOC duty (Art 36 hostile-witness)"),
    ("civil","CIVIL merit recruitment (Art 58)"),
    ("medcom","MEDCOM media regulator (Art 85)"),
    ("military","MILITARY (Art 86)"),("nomil","NOMIL consc. objection (Art 86)"),
    ("terror","TERROR (Art 86 hostile-witness)"),
]:
    summarize(col,{1},{2},label)

# CITREV_4: 0/1 multi-select dummy (1 = citizenship expressly guaranteed/irrevocable, 0 = not),
# NOT a 1/2 Yes/No variable -> adopt={1}, deny={0}.
summarize("citrev_4",{1},{0},"CITREV_4 irrevocable citizenship (Art 33) [0/1 dummy: adopt=1 deny=0]")

# CITDEP: protective value is 2 (deportation explicitly denied); adopt of protection = 2, deny = 1
summarize("citdep",{2},{1},"CITDEP protection-against-deportation (Art 33/34) [adopt=2 deny=1]")

# COMCHIEF: civilian C-i-C = Head of State (1); 'deny' = Head of Government (2). Rare flips.
summarize("comchief",{1},{2},"COMCHIEF Head-of-State C-in-C (Art 86)")

print("\n\n================ HU trajectories on key vars ================")
hu=df[df["country"]=="Hungary"].sort_values("year")
for col in ["flag","anthem","capital","citrev_4","citdep","asylum","milserv","civil","medcom","military","comchief","nomil","buildsoc"]:
    seq=[(int(y),int(v)) for y,v in hu[["year",col]].dropna().values if v in (1,2,3,4)]
    comp=[]
    for y,v in seq:
        if not comp or comp[-1][1]!=v: comp.append((y,v))
    print(f"   {col:10}:", comp)
print("   HU systid breaks:", [(int(y),int(s)) for y,s in hu[["year","systid"]].dropna().drop_duplicates("systid").values])

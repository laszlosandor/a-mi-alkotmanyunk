import pandas as pd, numpy as np
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)

EU = ["Ireland","Malta","Austria","Germany","Luxembourg","Finland","Slovenia","Slovak Republic",
"Sweden","Denmark","Greece","Spain","Portugal","Poland","Netherlands","Lithuania","Estonia",
"Czech Republic","Latvia","Cyprus","Croatia","Romania","France","Italy","Bulgaria","Belgium"]
nEU = ["Switzerland","Iceland","Norway","New Zealand","Canada","Australia","United Kingdom",
"South Korea","Costa Rica","Taiwan","Japan","Chile","Mauritius","Israel","Argentina",
"Uruguay","United States","Brazil","South Africa","India"]
cand = ["Serbia","Montenegro","Ukraine","North Macedonia"]
PEERS = set(EU+nEU+cand)

latest = (df[df["c_inforce"]==1].sort_values("year").drop_duplicates("cowcode", keep="last"))
N = latest[latest["year"]>=1990].copy()
eu = N[N["country"].isin(EU)]

# current in-force systid per cowcode
cur_sys = latest.set_index("cowcode")["systid"].to_dict()
cc2name = latest.set_index("cowcode")["country"].to_dict()

def walk(col, adopt, deny):
    """Return transitions list: (cowcode,name,y0,v0,y1,v1,kind,within,peer)."""
    out=[]
    d = df[["cowcode","country","year","systid",col]].dropna(subset=[col])
    for cc,g in d.groupby("cowcode"):
        g=g.sort_values("year")
        prev=None
        for _,r in g.iterrows():
            v=r[col]
            if v in (96,97,98,99): 
                continue   # skip residual codes
            if prev is None:
                prev=(r["year"],v,r["systid"]); continue
            if v!=prev[1]:
                y0,v0,s0=prev; y1,v1,s1=r["year"],v,r["systid"]
                kind=None
                if v0 in adopt and v1 in deny: kind="repeal"
                elif v0 in deny and v1 in adopt: kind="adopt"
                if kind:
                    within = (s0==s1==cur_sys.get(cc))
                    out.append((cc,r["country"],int(y0),v0,int(y1),v1,kind,within,r["country"] in PEERS))
                prev=(r["year"],v,r["systid"])
    return out

def summarize(col,adopt,deny,label):
    tr=walk(col,adopt,deny)
    rep=[t for t in tr if t[6]=="repeal"]; ado=[t for t in tr if t[6]=="adopt"]
    net=len(ado)-len(rep)
    win_rep=[t for t in rep if t[7]]
    win_rep_modern_peer=[t for t in win_rep if t[4]>=1990 and t[8]]
    # post-1990 net (transitions with end-year >=1990)
    rep90=[t for t in rep if t[4]>=1990]; ado90=[t for t in ado if t[4]>=1990]
    print(f"\n### {label}  [{col}] adopt={adopt} deny={deny}")
    print(f"   all-time: adopts {len(ado)}, repeals {len(rep)}, net {net}")
    print(f"   post-1990: adopts {len(ado90)}, repeals {len(rep90)}, net {len(ado90)-len(rep90)}")
    print(f"   within-current-system repeals (all): {len(win_rep)}")
    for t in win_rep:
        print(f"      Wrepeal {t[1]} {t[2]}({int(t[3])})->{t[4]}({int(t[5])}) peer={t[8]}")
    print(f"   >>> MODERN (>=1990) WITHIN-SYSTEM PEER repeals: {len(win_rep_modern_peer)}")
    for t in win_rep_modern_peer:
        print(f"      *** {t[1]} {t[2]}->{t[4]}")
    # list a few non-within (regime-replacement) repeals among peers for context
    peer_rep=[t for t in rep if t[8]]
    print(f"   peer repeals total (incl. regime-replacement): {len(peer_rep)} -> "+
          ", ".join(sorted({t[1] for t in peer_rep})) )

summarize("referen",{1},{2},"Referendum provided")
summarize("initiat",{1},{2},"Citizen initiative (referenda from below)")
summarize("oversght",{1,2,3},{4},"Electoral commission/court (any vs neither)")
summarize("voteun",{1},{2},"Universal suffrage claim")
summarize("freeelec",{1},{2},"Secret ballot")
summarize("compvote",{1},{2},"Compulsory voting")
summarize("part",{1},{2},"Refers to political parties")
summarize("partrght",{1},{2},"Right to form parties")
summarize("lhelsys",{1,2,3},{4},"Electoral system specified (vs not)")

# --- identify EU adopters of key minority cells ---
print("\n\n================ EU adopter lists ================")
print("oversght=1 (Electoral Commission) EU:", sorted(eu[eu['oversght']==1]['country'].tolist()))
print("oversght=4 (Neither) EU:", sorted(eu[eu['oversght']==4]['country'].tolist()))
print("initiat=1 EU:", sorted(eu[eu['initiat']==1]['country'].tolist()))
print("referen=2 (NO referendum) EU:", sorted(eu[eu['referen']==2]['country'].tolist()))
print("referen=1 EU count:", (eu['referen']==1).sum())
print("compvote=1 EU:", sorted(eu[eu['compvote']==1]['country'].tolist()))
print("voteun=2 (no universal claim) EU:", sorted(eu[eu['voteun']==2]['country'].tolist()))
print("votemin=1 (age 18) EU:", sorted(eu[eu['votemin']==1]['country'].tolist()))
print("lhterm=4 EU:", sorted(eu[eu['lhterm']==4]['country'].tolist()))
print("lhterm=5 EU:", sorted(eu[eu['lhterm']==5]['country'].tolist()))
print("lhelsys=1 (one method) EU:", sorted(eu[eu['lhelsys']==1]['country'].tolist()))
print("lhelsys=4 (No, not specified) EU:", sorted(eu[eu['lhelsys']==4]['country'].tolist()))

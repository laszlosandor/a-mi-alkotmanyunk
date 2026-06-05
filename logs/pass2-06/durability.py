import sys, pandas as pd, numpy as np
sys.path.insert(0,"logs/pass2")
from leg_helper import EU, NEU, CAND, SCORE

PEERS = EU | NEU | CAND
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)
# current systid per cowcode = systid of latest in-force row
inf = df[df.c_inforce==1].sort_values("year").drop_duplicates("cowcode", keep="last")
cur_sys = dict(zip(inf.cowcode, inf.systid))
cc_country = dict(zip(inf.cowcode, inf.country))
RESID = {90,96,97,98,99,0}

def walk(col, adopt, deny):
    """Return per-cowcode transition records for a binary adopt/deny variable."""
    recs=[]
    for cc, g in df.groupby("cowcode"):
        g = g.sort_values("year")
        seq=[]
        for _,r in g.iterrows():
            v=r[col]
            if pd.isna(v): continue
            v=int(v) if float(v).is_integer() else v
            if v in RESID: continue
            seq.append((r["year"], v, r["systid"]))
        # collapse consecutive identical values
        coll=[]
        for y,v,s in seq:
            if not coll or coll[-1][1]!=v: coll.append((y,v,s))
        for i in range(1,len(coll)):
            y0,v0,s0=coll[i-1]; y1,v1,s1=coll[i]
            if v0 in adopt and v1 in deny:
                recs.append(dict(cc=cc,country=cc_country.get(cc,cc),kind="repeal",
                                 y0=y0,y1=y1,W=(s1==cur_sys.get(cc) and s0==cur_sys.get(cc)),
                                 modern=y1>=1990, peer=cc_country.get(cc,"") in PEERS))
            elif v0 in deny and v1 in adopt:
                recs.append(dict(cc=cc,country=cc_country.get(cc,cc),kind="add",
                                 y0=y0,y1=y1,W=(s1==cur_sys.get(cc) and s0==cur_sys.get(cc)),
                                 modern=y1>=1990, peer=cc_country.get(cc,"") in PEERS))
    return pd.DataFrame(recs)

def cat_walk(col):
    """Directional switches for categorical variables (collapse residuals)."""
    recs=[]
    for cc, g in df.groupby("cowcode"):
        g=g.sort_values("year"); seq=[]
        for _,r in g.iterrows():
            v=r[col]
            if pd.isna(v): continue
            v=int(v) if float(v).is_integer() else v
            if v in RESID: continue
            seq.append((r["year"],v,r["systid"]))
        coll=[]
        for y,v,s in seq:
            if not coll or coll[-1][1]!=v: coll.append((y,v,s))
        for i in range(1,len(coll)):
            y0,v0,s0=coll[i-1]; y1,v1,s1=coll[i]
            recs.append(dict(cc=cc,country=cc_country.get(cc,cc),frm=v0,to=v1,y=y1,
                             W=(s1==cur_sys.get(cc)),modern=y1>=1990,peer=cc_country.get(cc,"") in PEERS))
    return pd.DataFrame(recs)

def report_binary(name,col,adopt=(1,),deny=(2,)):
    t=walk(col,set(adopt),set(deny))
    nad=int((inf[col].isin(adopt)).sum())
    if len(t)==0:
        print(f"{name:30s} adopters={nad:3d}  repeals: 0 total");return
    rep=t[t.kind=="repeal"]; add=t[t.kind=="add"]
    rep_W=rep[rep.W]; rep_Wm=rep_W[rep_W.modern]; rep_Wm_peer=rep_Wm[rep_Wm.peer]
    net90 = int((add.modern).sum()) - int((rep.modern).sum())
    print(f"{name:30s} adopters={nad:3d}  repeals_total={len(rep):2d}  within-sys={len(rep_W):2d}  modern-W={len(rep_Wm):2d}  modern-W-PEER={len(rep_Wm_peer):2d}  net90={net90:+d}")
    if len(rep_Wm_peer): print("      PEER modern within-sys repeals:", [(r.country,r.y0,r.y1) for r in rep_Wm_peer.itertuples()])
    elif len(rep_Wm): print("      modern within-sys repeals (non-peer):", [(r.country,r.y1) for r in rep_Wm.itertuples()][:8])

print("=== BINARY adopt(1)/deny(2) durability (executive) ===")
for name,col in [("HoS dismissable HOSDISS","hosdiss"),("HoS decree HOSDEC","hosdec"),
                 ("HoS pardon HOSPARD","hospard"),("HoG dismissable HOGDISS","hogdiss"),
                 ("HoG decree HOGDEC","hogdec"),("Deputy exec DEPEXEC","depexec"),
                 ("Cabinet CABINET","cabinet"),("Military MILITARY","military"),
                 ("Civil service CIVIL","civil")]:
    report_binary(name,col)

print("\n=== CHECKBOX-style 1(checked)/... durability (looser; 0=unchecked not explicit deny) ===")
for name,col in [("HoS removal ground: constn HOSDCOND_4","hosdcond_4"),
                 ("HoS dismissal via CC HOSADISS_8","hosadiss_8"),
                 ("No-confidence ground HOGDCOND_1","hogdcond_1"),
                 ("Cabinet appointed by HoG CABAPPT_2","cabappt_2"),
                 ("Legislature declares war WAR_4","war_4")]:
    report_binary(name,col,adopt=(1,),deny=(0,2))

print("\n=== CATEGORICAL directional switches (peers, with modern flag) ===")
for name,col in [("HoS selection HOSELECT","hoselect"),("HoS term limits HOSTERML","hosterml"),
                 ("HoS immunity HOSIMM","hosimm"),("Commander-in-chief COMCHIEF","comchief"),
                 ("HoG selection HOGELECT","hogelect")]:
    t=cat_walk(col); pe=t[t.peer]; pm=pe[pe.modern]
    print(f"\n{name}: peer switches total={len(pe)}, peer MODERN switches={len(pm)}")
    for r in pm.itertuples():
        tag="(W)" if r.W else ""
        print(f"    {r.country} {int(r.y)}: {r.frm}->{r.to} {tag}")

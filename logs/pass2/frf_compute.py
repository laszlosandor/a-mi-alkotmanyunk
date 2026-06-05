#!/usr/bin/env python3
"""Pass-2 prevalence + durability for topic 02 (fundamental-rights-and-freedoms)."""
import pandas as pd, numpy as np

CSV = "data/characteristics/ccpcnc_v5.csv"

VARS = [
 "dignity","equal","rulelaw","binding","inalrght","devlpers",
 "equalgr_1","equalgr_2","equalgr_4","equalgr_5","equalgr_6","equalgr_7","equalgr_8","equalgr_9","equalgr_10","equalgr_12",
 "life","torture","cruelty","cappun","corppun","slave",
 "habcorp","dueproc","fairtri","speedtri","pubtri","presinoc","wolaw","expost","doubjep","miranda",
 "couns","counscos","examwit","rghtapp","falseimp","jury","prerel","trilang","juvenile","debtors","vicright",
 "privacy","infoacc","libel",
 "freerel","opinion","offrel","seprel","rellawv","reltax","nomil",
 "express","press","censor","medcom","govmed","medmark_3","petition",
 "assem","assoc","part","partrght","partprh",
 "freemove","resenex","nat","natcit","citren","citdep","citrev_1","citrev_2","citrev_4","asylum","excrim",
 "lang","langprot","childpro",
 "ombuds","hr",
]
META = ["cowcode","country","year","systid","c_inforce"]
USE = META + sorted(set(VARS))

W = {
 "Ireland":(0.751,"EU"),"Malta":(0.726,"EU"),"Austria":(0.721,"EU"),"Germany":(0.711,"EU"),
 "Luxembourg":(0.701,"EU"),"Finland":(0.697,"EU"),"Slovenia":(0.678,"EU"),"Slovakia":(0.671,"EU"),
 "Sweden":(0.668,"EU"),"Denmark":(0.661,"EU"),"Greece":(0.651,"EU"),"Spain":(0.643,"EU"),
 "Portugal":(0.642,"EU"),"Poland":(0.635,"EU"),"Netherlands":(0.629,"EU"),"Lithuania":(0.627,"EU"),
 "Estonia":(0.618,"EU"),"Czech Republic":(0.616,"EU"),"Latvia":(0.597,"EU"),"Cyprus":(0.591,"EU"),
 "Croatia":(0.569,"EU"),"Romania":(0.559,"EU"),"France":(0.555,"EU"),"Italy":(0.547,"EU"),
 "Bulgaria":(0.537,"EU"),"Belgium":(0.536,"EU"),
 "Switzerland":(0.490,"nonEU"),"Iceland":(0.486,"nonEU"),"Norway":(0.468,"nonEU"),
 "New Zealand":(0.369,"nonEU"),"Canada":(0.366,"nonEU"),"Australia":(0.363,"nonEU"),
 "United Kingdom":(0.357,"nonEU"),"South Korea":(0.344,"nonEU"),"Costa Rica":(0.330,"nonEU"),
 "Taiwan":(0.324,"nonEU"),"Japan":(0.322,"nonEU"),"Chile":(0.302,"nonEU"),"Mauritius":(0.300,"nonEU"),
 "Israel":(0.300,"nonEU"),"Argentina":(0.299,"nonEU"),"Uruguay":(0.291,"nonEU"),
 "United States of America":(0.282,"nonEU"),"Brazil":(0.235,"nonEU"),"South Africa":(0.189,"nonEU"),
 "India":(0.139,"nonEU"),
 "Serbia":(0.305,"cand"),"Montenegro":(0.255,"cand"),"Ukraine":(0.251,"cand"),"Macedonia":(0.229,"cand"),
}
ALIAS = {
 "Czech Republic":"Czech Republic","Korea, Republic of":"South Korea","Korea (Republic of)":"South Korea",
 "Republic of Korea":"South Korea","South Korea":"South Korea",
 "United States":"United States of America","United States of America":"United States of America",
 "United Kingdom of Great Britain and Northern Ireland":"United Kingdom","United Kingdom":"United Kingdom",
 "Macedonia (Former Yugoslav Republic of)":"Macedonia","North Macedonia":"Macedonia","Macedonia":"Macedonia",
 "Slovak Republic":"Slovakia","Slovakia":"Slovakia",
}

# positive (substantive "adopted/protective") value set per variable
POS = {v:{1} for v in VARS}
POS.update({
 "torture":{1,2,3},"cruelty":{1,2},"slave":{1,2,3},"cappun":{1},"corppun":{1,2},
 "examwit":{3},"offrel":{3},"censor":{1},"govmed":{3},"citdep":{2},"excrim":{2,3},
 "lang":{1,3},"resenex":{4},"partprh":{1,2,3},"nat":{1,2,3,4},
})
# negative set for flip detection (explicit "no/denied/allowed")
NEG = {v:{2} for v in VARS}
NEG.update({
 "torture":{4},"cruelty":{3},"slave":{4},"cappun":{3},"corppun":{3},"examwit":{4},
 "offrel":{1,2},"censor":{3},"govmed":{1,2},"citdep":{1},"excrim":{1},"lang":{2,5},
 "resenex":{1,2,3},"partprh":{4},
})
UNKNOWN = {90,96,97,98,99,0}  # treated as missing for flip walk (0 = checkbox-unchecked handled separately)

def rate(series, pos):
    # denominator = full group size (NA and 90/96/97/98 count in denominator, not numerator)
    if len(series)==0: return float("nan")
    return round(100*series.isin(pos).sum()/len(series))

def wrate(sub, var, pos):
    num = sub.loc[sub[var].isin(pos),"score"].sum()
    den = sub["score"].sum()
    return round(100*num/den) if den else float("nan")

def main():
    df = pd.read_csv(CSV, usecols=USE, low_memory=False)
    inforce = df[df["c_inforce"]==1].copy()
    latest = inforce.sort_values("year").drop_duplicates("cowcode", keep="last")
    snap = latest[latest["year"]>=1990].copy()
    def wkey(n):
        if n in W: return n
        if n in ALIAS and ALIAS[n] in W: return ALIAS[n]
        return None
    snap["wkey"]=snap["country"].map(wkey)
    snap["score"]=snap["wkey"].map(lambda k:W[k][0] if k in W else np.nan)
    snap["status"]=snap["wkey"].map(lambda k:W[k][1] if k in W else "other")
    EU=snap[snap["status"]=="EU"]; NE=snap[snap["status"]=="nonEU"]; CA=snap[snap["status"]=="cand"]
    hu=snap[snap["country"]=="Hungary"].iloc[0]

    # checkbox vars: 0 means unchecked (=not adopted); keep 0 in denominator
    print("N:",len(snap),"EU:",len(EU),"nonEU:",len(NE),"cand:",len(CA))
    print("\n=== §2 PREVALENCE  var | pos | raw | EU | EUw | nEU | cand | HU ===")
    for v in VARS:
        pos=POS[v]
        hu_v = hu[v]
        hu_disp = int(hu_v) if pd.notna(hu_v) else None
        print(f"{v:10s} pos={sorted(pos)!s:10s} | raw {rate(snap[v],pos):>3} | EU {rate(EU[v],pos):>3} | EUw {wrate(EU,v,pos):>3} | nEU {rate(NE[v],pos):>3} | cand {rate(CA[v],pos):>3} | HU {hu_disp}")

    # sub-metrics with alt positive sets
    print("\n=== §2b ALT readings (var:posset -> raw/EU/EUw/nEU/cand) ===")
    alts = {
     "torture_univ":("torture",{1}),"cruelty_univ":("cruelty",{1}),
     "cappun_any":("cappun",{1,2}),"slave_univ":("slave",{1}),
     "censor_incl_exc":("censor",{1,2}),"examwit_any":("examwit",{1,2,3}),
     "lang_official_only":("lang",{1}),"offrel_establish":("offrel",{1,2}),
     "citrev4_irrev":("citrev_4",{1}),"excrim_prohibits":("excrim",{2}),
     "resenex_restricts":("resenex",{1,2,3}),
    }
    for name,(v,pos) in alts.items():
        print(f"{name:20s} {v}:{sorted(pos)} | raw {rate(snap[v],pos)} EU {rate(EU[v],pos)} EUw {wrate(EU,v,pos)} nEU {rate(NE[v],pos)} cand {rate(CA[v],pos)}")

    # EU adopter/non-adopter lists for a few decision-critical vars
    print("\n=== §2c EU member lists (adopters of positive set) ===")
    for v in ["dignity","equalgr_7","equalgr_8","censor","medcom","seprel","offrel","habcorp","presinoc","wolaw","miranda","dueproc","binding","inalrght","langprot","asylum","partrght","citrev_4","speedtri","counscos","nomil","libel","devlpers"]:
        ad=sorted(EU.loc[EU[v].isin(POS[v]),"country"].tolist())
        print(f"{v:10s} ({len(ad)}/26): {ad}")

    # ---- durability ----
    cur_sys = snap.set_index("cowcode")["systid"].to_dict()
    cur_country = snap.set_index("cowcode")["country"].to_dict()
    statusmap = snap.set_index("cowcode")["status"].to_dict()
    full = df.dropna(subset=["year"]).copy()

    def walk(cow, v):
        """return list of (year, state) collapsed, state in {'+','-'} for known values"""
        sub=full[full["cowcode"]==cow].sort_values("year")
        seq=[]
        for _,r in sub.iterrows():
            val=r[v]
            if pd.isna(val): continue
            val=int(val)
            if val in POS[v]: st='+'
            elif val in NEG[v]: st='-'
            else: continue
            if seq and seq[-1][1]==st: continue
            seq.append((int(r["year"]),st,int(r["systid"]) if pd.notna(r["systid"]) else None))
        return seq

    print("\n=== §3 DURABILITY (in-force adopters; within-system change; modern removals; spreading) ===")
    inforce_cows=set(snap["cowcode"])
    for v in VARS:
        seqs={c:walk(c,v) for c in full["cowcode"].unique()}
        # in-force adopters (latest snapshot positive)
        adopters=[c for c in inforce_cows if (snap.loc[snap["cowcode"]==c,v].isin(POS[v]).any())]
        # within current system change: among adopters, value changed within current systid
        changed_within=0
        for c in adopters:
            sid=cur_sys.get(c)
            sq=[t for t in seqs[c] if t[2]==sid]
            if len({t[1] for t in sq})>1:
                changed_within+=1
        # modern within-system removals: ALL in-force cowcodes (incl. those now negative),
        # positive->negative transition within current systid at year>1990
        modern_W=[]
        for c in inforce_cows:
            sid=cur_sys.get(c)
            sq=[t for t in seqs[c] if t[2]==sid]
            for i in range(1,len(sq)):
                if sq[i-1][1]=='+' and sq[i][1]=='-' and sq[i][0]>1990:
                    tag="(PEER)" if statusmap.get(c) in ("EU","nonEU","cand") else ""
                    modern_W.append(f"{cur_country.get(c)} {sq[i][0]}{tag}")
        # spreading: count cowcodes with a neg/absent->pos transition at year>1990 (additions)
        add=0
        for c,sq in seqs.items():
            for i in range(1,len(sq)):
                if sq[i-1][1]=='-' and sq[i][1]=='+' and sq[i][0]>1990:
                    add+=1; break
        # lifetime repeals
        life_rep=sum(1 for c,sq in seqs.items() for i in range(1,len(sq)) if sq[i-1][1]=='+' and sq[i][1]=='-')
        print(f"{v:10s} adopters_inforce={len(adopters):3d} changed_within={changed_within:2d} life_repeals={life_rep:2d} add_post1990={add:3d} | modernW={modern_W[:8]}")

if __name__=="__main__":
    main()

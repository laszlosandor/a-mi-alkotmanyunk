import pandas as pd, numpy as np

VARS = ["execnum","hoshog","hosid","hogid","hoselect","hoselsys","hosterm","hosterml","hosage",
"hosdiss","hosdcond_1","hosdcond_2","hosdcond_3","hosdcond_4","hosdcond_5",
"hospdiss_1","hospdiss_2","hospdiss_3","hosadiss_2","hosadiss_8","hossucc","hosimm","hosdec","hospard",
"hogname","hogelect","hogterm","hogterml","hoglegr","hogdiss","hogdcond_1","hogpdiss_1","hogpdiss_3","hogsucc","hogimm","hogdec","hogpard",
"depexec","cabinet","cabappt_1","cabappt_2","cabappr_3","cabappr_6","cabappr_7","cabcoll","cabrestl","cabrestm_5",
"intexec","invexe","legdiss","legapp","override","oath",
"headforn","warap","military","comchief","civil","illadmin"]
cols = ["country","cowcode","year","c_inforce","systid"]+VARS
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", usecols=cols, low_memory=False)
latest = df[df.c_inforce==1].sort_values("year").drop_duplicates("cowcode", keep="last")
latest = latest[latest.year>=1990].copy()   # drop 15 defunct pre-1990 -> N=200
assert latest.shape[0]==200, latest.shape

# weights (post-multiplier) from PLAN 2c; name as in CCP
EUW = {"Ireland":0.751,"Malta":0.726,"Austria":0.721,"Germany":0.711,"Luxembourg":0.701,
"Finland":0.697,"Slovenia":0.678,"Slovak Republic":0.671,"Sweden":0.668,"Denmark":0.661,
"Greece":0.651,"Spain":0.643,"Portugal":0.642,"Poland":0.635,"Netherlands":0.629,
"Lithuania":0.627,"Estonia":0.618,"Czech Republic":0.616,"Latvia":0.597,"Cyprus":0.591,
"Croatia":0.569,"Romania":0.559,"France":0.555,"Italy":0.547,"Bulgaria":0.537,"Belgium":0.536}
NEU = {"Switzerland":0.490,"Iceland":0.486,"Norway":0.468,"New Zealand":0.369,"Canada":0.366,
"Australia":0.363,"United Kingdom":0.357,"South Korea":0.344,"Costa Rica":0.330,"Taiwan":0.324,
"Japan":0.322,"Chile":0.302,"Mauritius":0.300,"Israel":0.300,"Argentina":0.299,"Uruguay":0.291,
"United States":0.282,"Brazil":0.235,"South Africa":0.189,"India":0.139}
CAND = {"Serbia":0.305,"Montenegro":0.255,"Ukraine":0.251,"North Macedonia":0.229}
EU=set(EUW); NEUset=set(NEU); CANDset=set(CAND)
# 6 EU monarchies
MON = {"Belgium","Denmark","Luxembourg","Netherlands","Spain","Sweden"}
EU_REP = EU - MON   # 20 EU republics

for nm,s in {**EUW,**NEU,**CAND}.items():
    assert nm in set(latest.country), nm
latest["pool"]=np.where(latest.country.isin(EU),"EU",
                np.where(latest.country.isin(NEUset),"nEU",
                np.where(latest.country.isin(CANDset),"cand","other")))
latest["score"]=latest.country.map({**EUW,**NEU,**CAND}).fillna(0.0)
HU = latest[latest.country=="Hungary"].iloc[0]
EU_TOTAL = sum(EUW.values()); EUREP_TOTAL=sum(EUW[c] for c in EU_REP)

def rate(col, vals, among=None):
    """% of the 'among' pool whose col is in vals. among: None=all200, 'EU','nEU','cand','EUrep'."""
    if among is None: sub=latest
    elif among=="EU": sub=latest[latest.country.isin(EU)]
    elif among=="EUrep": sub=latest[latest.country.isin(EU_REP)]
    elif among=="nEU": sub=latest[latest.country.isin(NEUset)]
    elif among=="cand": sub=latest[latest.country.isin(CANDset)]
    n=len(sub); k=sub[col].isin(vals).sum()
    return 100*k/n if n else float('nan')

def euw(col, vals, rep=False):
    sub=latest[latest.country.isin(EU_REP if rep else EU)]
    tot=EUREP_TOTAL if rep else EU_TOTAL
    num=sub.loc[sub[col].isin(vals),"score"].sum()
    return 100*num/tot

def row(label,col,vals,rep=False):
    huv=HU[col]
    huv = "" if pd.isna(huv) else (str(int(huv)) if float(huv).is_integer() else str(huv))
    r=f"{label:52s} raw={rate(col,vals):4.0f} EU={rate(col,vals,'EU'):4.0f} EUw={euw(col,vals):4.0f} nEU={rate(col,vals,'nEU'):4.0f} cand={rate(col,vals,'cand'):4.0f} HU={huv}"
    if rep: r+=f"  [EUrep={rate(col,vals,'EUrep'):.0f} EUrepW={euw(col,vals,rep=True):.0f}]"
    return r

print("N=",len(latest)," EU=",len(EU)," nEU=",len(NEUset)," cand=",len(CANDset)," EU_rep=",len(EU_REP))
print("Hungary cowcode",int(HU.cowcode),"year",int(HU.year))
print("\n### EXECUTIVE STRUCTURE (Art 52) — cross-ref topic04")
print(row("two executives (execnum=3)","execnum",[3]))
print(row("cabinet mentioned (cabinet=1)","cabinet",[1]))
print(row("cabinet any-collective (cabcoll in 2,3,4)","cabcoll",[2,3,4]))
print(row("  cabcoll=4 collective exc HoG","cabcoll",[4]))
print(row("  cabcoll=2 only collective","cabcoll",[2]))

print("\n### HOS SELECTION/TERM (Art 47)")
print(row("HoS hereditary monarchy (hoselect=1)","hoselect",[1]))
print(row("HoS direct by citizens (hoselect=2)","hoselect",[2],rep=True))
print(row("HoS indirect/elite (hoselect=3)","hoselect",[3],rep=True))
print(row("oath to constitution (oath=1)","oath",[1]))
# term length
print("HOSTERM distribution among EU republics (years):")
sub=latest[latest.country.isin(EU_REP)]
print(sub.groupby("hosterm").country.apply(lambda s:", ".join(sorted(s))).to_string())
print("HU hosterm=",HU.hosterm," hosterml=",HU.hosterml," hosage=",HU.hosage)

print("\n### HOS TERM LIMITS (Art 48)")
print(row("re-elect: only two successive (hosterml=4)","hosterml",[4],rep=True))
print(row("re-elect: only two total (hosterml=2)","hosterml",[2],rep=True))
print(row("re-elect: only one term (hosterml=1)","hosterml",[1],rep=True))
print(row("no successive (hosterml=3)","hosterml",[3],rep=True))
print(row("explicit no limit (hosterml=5)","hosterml",[5],rep=True))
print("HOSTERML distribution among EU republics:")
print(sub.groupby("hosterml").country.apply(lambda s:", ".join(sorted(s))).to_string())

print("\n### HOS SUCCESSION (Art 48)")
print(row("succession: legislature/Speaker (hossucc=2)","hossucc",[2],rep=True))
print(row("succession: normal process (hossucc=1)","hossucc",[1],rep=True))
print(row("succession: line of succession (hossucc=4)","hossucc",[4],rep=True))
print("HOSSUCC distribution EU republics:")
print(sub.groupby("hossucc").country.apply(lambda s:", ".join(sorted(s))).to_string())
print("HU hossucc=",HU.hossucc," depexec=",HU.depexec)
print(row("deputy executive specified (depexec=1)","depexec",[1]))

print("\n### HOS POWERS (Art 49) — cross-ref topic04")
print(row("HoS promulgates/may reject law (legapp=1)","legapp",[1]))
print(row("  that veto overridable (override=1)","override",[1]))
print(row("HoS pardon (hospard=1)","hospard",[1]))
print(row("HoS dissolves legislature (legdiss=1)","legdiss",[1]))
print(row("HoS decree power (hosdec=1)","hosdec",[1]))
print(row("foreign rep = HoS (headforn=1)","headforn",[1]))

print("\n### HOS REMOVAL & IMMUNITY (Art 51)")
print(row("provisions to dismiss HoS (hosdiss=1)","hosdiss",[1],rep=True))
print(row("  ground treason (hosdcond_3=1)","hosdcond_3",[1],rep=True))
print(row("  ground constit. violation (hosdcond_4=1)","hosdcond_4",[1],rep=True))
print(row("  ground crimes/conduct (hosdcond_2=1)","hosdcond_2",[1],rep=True))
print(row("  ground general dissatisfaction (hosdcond_1=1)","hosdcond_1",[1],rep=True))
print(row("  proposer = first chamber (hospdiss_2=1)","hospdiss_2",[1],rep=True))
print(row("  approver = Const Court (hosadiss_8=1)","hosadiss_8",[1],rep=True))
print(row("  approver = first chamber (hosadiss_2=1)","hosadiss_2",[1],rep=True))
print(row("HoS immunity any (hosimm in 1,2)","hosimm",[1,2],rep=True))
print(row("  HoS limited immunity (hosimm=2)","hosimm",[2],rep=True))
print(row("  HoS absolute immunity (hosimm=1)","hosimm",[1],rep=True))
print("HU hosdiss=",HU.hosdiss,"hosdcond_3=",HU.hosdcond_3,"hosdcond_4=",HU.hosdcond_4,"hospdiss_2=",HU.hospdiss_2,"hosadiss_8=",HU.hosadiss_8,"hosimm=",HU.hosimm)

print("\n\n=================== PART 2 ===================")
print("\n### GOVERNMENT FORMATION (Art 53)")
print(row("HoG appointed multi-body incl legis (hogelect=4)","hogelect",[4]))
print(row("HoG elected by elite/legislature alone (hogelect=3)","hogelect",[3]))
print(row("HoG by citizens (hogelect=2)","hogelect",[2]))
print("HOGELECT distribution EU:")
sub=latest[latest.country.isin(EU)]
print(sub.groupby("hogelect").country.apply(lambda s:", ".join(sorted(s))).to_string())
print(row("cabinet appointer incl HoS (cabappt_1=1)","cabappt_1",[1]))
print(row("cabinet appointer incl HoG (cabappt_2=1)","cabappt_2",[1]))
print(row("cabinet approver = first chamber (cabappr_3=1)","cabappr_3",[1]))
print(row("cabinet appr: directed by maj/legis (cabappr_6=1)","cabappr_6",[1]))
print(row("cabinet appr: directed by elec results (cabappr_7=1)","cabappr_7",[1]))
print("HU hogelect=",HU.hogelect," cabappt_1=",HU.cabappt_1," cabappt_2=",HU.cabappt_2," cabappr_3=",HU.cabappr_3)

print("\n### PRIME MINISTER (Art 54)")
print(row("PM role: must be member of legis (hoglegr=1)","hoglegr",[1]))
print(row("PM role: may or may not be member (hoglegr=3)","hoglegr",[3]))
print(row("PM role: cannot be member (hoglegr=2)","hoglegr",[2]))
print(row("cabinet appointer = HoG (cabappt_2=1)","cabappt_2",[1]))
print("HOGLEGR distribution EU:")
print(sub.groupby("hoglegr").country.apply(lambda s:", ".join(sorted(s))).to_string())
print("HU hoglegr=",HU.hoglegr," hogterml=",HU.hogterml)

print("\n### MINISTERS (Art 55)")
print(row("cabinet/ministers mentioned (cabinet=1)","cabinet",[1]))
print(row("min role in legis: may/may not (cabrestl=3)","cabrestl",[3]))
print(row("min role in legis: must be member (cabrestl=1)","cabrestl",[1]))
print(row("min role in legis: cannot be member (cabrestl=2)","cabrestl",[2]))
print(row("min must be citizen (cabrestm_5=1)","cabrestm_5",[1]))
print("CABRESTL distribution EU:")
print(sub.groupby("cabrestl").country.apply(lambda s:", ".join(sorted(s))).to_string())
print("HU cabrestl=",HU.cabrestl)

print("\n### CONSTRUCTIVE NO-CONFIDENCE (Art 56) — cross-ref topic04/05")
print(row("Government dismissable (hogdiss=1)","hogdiss",[1]))
print(row("  ground = no confidence/dissatisf (hogdcond_1=1)","hogdcond_1",[1]))
print(row("  proposer = first chamber (hogpdiss_3=1)","hogpdiss_3",[1]))
print(row("  proposer = HoS (hogpdiss_1=1)","hogpdiss_1",[1]))
print("HU hogdiss=",HU.hogdiss," hogdcond_1=",HU.hogdcond_1," hogpdiss_3=",HU.hogpdiss_3)

print("\n### GOVERNMENT POWERS (Art 57)")
print(row("HoG decree power (hogdec=1)","hogdec",[1]))
print("HU hogdec=",HU.hogdec)

print("\n### CIVIL SERVICE / ADMINISTRATION (Art 58)")
print(row("meritocratic civil service (civil=1)","civil",[1]))
print(row("protection vs illegal admin acts (illadmin=1)","illadmin",[1]))
print("HU civil=",HU.civil," illadmin=",HU.illadmin)
print("CIVIL adopters in EU:")
print(sub[sub.civil==1].country.tolist())

print("\n### ARMED FORCES (Art 86)")
print(row("military mentioned (military=1)","military",[1]))
print(row("commander-in-chief = HoS (comchief=1)","comchief",[1]))
print(row("commander-in-chief = HoG (comchief=2)","comchief",[2]))
print(row("comchief = other/civilian-min (comchief=96)","comchief",[96]))
print(row("war approval = first chamber (warap=4)","warap",[4]))
print(row("war approval = both chambers (warap=6)","warap",[6]))
print("COMCHIEF distribution EU:")
print(sub.groupby("comchief").country.apply(lambda s:", ".join(sorted(s))).to_string())
print("HU military=",HU.military," comchief=",HU.comchief," warap=",HU.warap)

print("\n### OVERSIGHT (Art 45) & DISSOLUTION (Art 46) — cross-ref topic04/05")
print(row("interpellation/exec must report (intexec in 1,2,3)","intexec",[1,2,3]))
print(row("legislature investigates exec (invexe=1)","invexe",[1]))
print(row("HoS dissolves legislature (legdiss=1)","legdiss",[1]))

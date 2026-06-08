import sys, pandas as pd
sys.path.insert(0, "logs/pass2")
from leg_helper import snapshot, SCORE, EU, NEU, CAND

latest = snapshot()
N = len(latest);
print(f"N={N}  EU={sum(latest.pool=='EU')}  nEU={sum(latest.pool=='nEU')}  cand={sum(latest.pool=='cand')}  other={sum(latest.pool=='other')}")
assert "Hungary" not in EU

eu = latest[latest.pool=="EU"].copy()
# EU republics = EU members not hereditary HoS (hoselect != 1)
eu_rep = eu[eu["hoselect"]!=1].copy()
print("EU republics n =", len(eu_rep), sorted(eu_rep.country.tolist()))
print("EU monarchies  =", sorted(eu[eu["hoselect"]==1].country.tolist()))

def hu_val(col):
    h = latest_all[(latest_all.country=="Hungary")].sort_values("year").tail(1)
    return h[col].iloc[0]

# need Hungary even though pool='other' is in latest; snapshot keeps it
latest_all = latest

def rates(col, adopted):
    def r(sub):
        return float("nan") if len(sub)==0 else 100.0*sub[col].isin(adopted).sum()/len(sub)
    euw = 100.0*eu.loc[eu[col].isin(adopted),"score"].sum()/eu["score"].sum()
    euwrep = 100.0*eu_rep.loc[eu_rep[col].isin(adopted),"score"].sum()/eu_rep["score"].sum()
    return dict(raw=r(latest), EU=r(eu), EUw=euw, EUrep=r(eu_rep), EUwrep=euwrep,
                nEU=r(latest[latest.pool=="nEU"]), cand=r(latest[latest.pool=="cand"]))

def line(label, col, adopted, rep=False):
    d = rates(col, adopted)
    hu = latest_all[latest_all.country=="Hungary"][col].iloc[0]
    if rep:
        print(f"{label:62s} raw{d['raw']:3.0f} EUrep{d['EUrep']:3.0f} EUwrep{d['EUwrep']:3.0f} nEU{d['nEU']:3.0f} cand{d['cand']:3.0f} | HU={hu}")
    else:
        print(f"{label:62s} raw{d['raw']:3.0f} EU{d['EU']:3.0f} EUw{d['EUw']:3.0f} nEU{d['nEU']:3.0f} cand{d['cand']:3.0f} | HU={hu}")

def members(col, adopted, pool=None):
    sub = eu if pool is None else latest[latest.pool==pool]
    return sorted(sub.loc[sub[col].isin(adopted),"country"].tolist())

print("\n### ART47 — HoS selection / term / limits (EU-republic denominator)")
line("HoS indirect (elected by elite/legislature) HOSELECT=3", "hoselect",[3], rep=True)
line("HoS direct (elected by citizens) HOSELECT=2", "hoselect",[2], rep=True)
line("HoS hereditary HOSELECT=1 (EU-26)", "hoselect",[1])
print("  indirect EU-rep members:", members("hoselect",[3], "EU"))
print("  HoS term distribution among EU republics:")
print(eu_rep.groupby("hosterm").country.apply(list))
line("HoS term = 5 yrs HOSTERM=5", "hosterm",[5], rep=True)

print("\n### ART48 — term limits, succession, deputy")
print("  HOSTERML distribution among EU republics (1=one,2=two total,3=no-succ,4=two-succ,5=none):")
print(eu_rep.groupby("hosterml").country.apply(list))
line("HoS limited to one or two terms HOSTERML in{1,2,4}", "hosterml",[1,2,4], rep=True)
line("HoS re-eligible once: two total(2) OR two successive(4)", "hosterml",[2,4], rep=True)
print("  HOSSUCC distribution EU republics (1=normal reselect,2=leg appoints,4=line):")
print(eu_rep.groupby("hossucc").country.apply(list))
line("Deputy executive specified DEPEXEC=1 (EU-26)", "depexec",[1])

print("\n### ART49 — HoS powers (cross-ref topic04; +foreign/treaty)")
line("HoS promulgates/may reject law LEGAPP=1 (topic04/05)","" if False else "hospard",[1])  # placeholder
line("HoS pardon HOSPARD=1", "hospard",[1])
line("HoS decree power HOSDEC=1", "hosdec",[1])
line("HoS represents state in foreign affairs HEADFORN=1","headforn",[1])
print("  HEADFORN distribution EU-26:", eu.groupby("headforn").country.apply(list).to_dict())

print("\n### ART51 — HoS removal / immunity")
line("Provisions to dismiss HoS HOSDISS=1", "hosdiss",[1])
line(" └ ground: violations of constitution HOSDCOND_4=1","hosdcond_4",[1])
line(" └ ground: crimes/conduct HOSDCOND_2=1","hosdcond_2",[1])
line(" └ ground: treason HOSDCOND_3=1","hosdcond_3",[1])
line(" └ ground: general dissatisfaction HOSDCOND_1=1","hosdcond_1",[1])
line(" └ approved by Constitutional Court HOSADISS_8=1","hosadiss_8",[1])
print("  HOSIMM distribution EU-26 (1=absolute,2=limited,3=denied):", eu.groupby("hosimm").country.apply(list).to_dict())
line("HoS immunity any (HOSIMM in{1,2})","hosimm",[1,2])
line("HoS absolute immunity HOSIMM=1","hosimm",[1])

print("\n### ART52/54/55 — government, PM, cabinet (cross-ref topic04 for EXECNUM/CABCOLL)")
line("Cabinet/ministers mentioned CABINET=1","cabinet",[1])
line("HoG appointed multi-body incl legislature HOGELECT=4","hogelect",[4])
line("Cabinet appointed by HoG CABAPPT_2=1","cabappt_2",[1])
line("Cabinet appointed by HoS CABAPPT_1=1","cabappt_1",[1])
line("Cabinet dismissed by HoG CABDISS_2=1","cabdiss_2",[1])
line("Cabinet dismissed by first chamber CABDISS_3=1","cabdiss_3",[1])
print("  CABCOLL distribution EU-26 (1=indiv,2=coll,3=either,4=coll-except-HoG):", eu.groupby("cabcoll").country.apply(list).to_dict())
line("Cabinet collectively responsible (any) CABCOLL in{2,3,4}","cabcoll",[2,3,4])
print("  HOGLEGR EU-26 (1=must be legislator,2=cannot,3=may/may not):", eu.groupby("hoglegr").country.apply(list).to_dict())
print("  CABRESTL EU-26 (1=must,2=cannot,3=may/may not):", eu.groupby("cabrestl").country.apply(list).to_dict())
line("HoG decree power HOGDEC=1","hogdec",[1])
print("  HOGTERM EU-26 distribution:", eu.groupby("hogterm").country.apply(list).to_dict())

print("\n### ART56 — no-confidence (constructive uncoded)")
line("Govt/HoG dismissable HOGDISS=1","hogdiss",[1])
line(" └ on no-confidence ground HOGDCOND_1=1","hogdcond_1",[1])

print("\n### ART86 — armed forces / civilian control / war")
line("Military/armed forces mentioned MILITARY=1","military",[1])
print("  COMCHIEF EU-26 (1=HoS,2=HoG,96=other):", eu.groupby("comchief").country.apply(list).to_dict())
line("Commander-in-chief = HoS COMCHIEF=1","comchief",[1])
line("Commander-in-chief = HoG COMCHIEF=2","comchief",[2])
line("Commander-in-chief = other/civilian-min COMCHIEF=96","comchief",[96])
print("  WAR declare EU-26 (who):")
for k in ['war_1','war_3','war_4','war_7']:
    d=rates(k,[1]); print(f"    {k}: EU{d['EU']:.0f} EUw{d['EUw']:.0f} raw{d['raw']:.0f} members={members(k,[1],'EU')}")
line("Legislature (1st chamber) declares war WAR_4=1","war_4",[1])
line("HoS declares war WAR_1=1","war_1",[1])

print("\n### ART58 — civil service / merit")
line("Meritocratic civil service CIVIL=1","civil",[1])

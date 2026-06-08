import pandas as pd

# Composite scores after EU multiplier, from PLAN.md §2c / country-weights.md (ranks 1-50).
# Keyed by CCP `country` name.
SCORE = {
 "Ireland":0.751,"Malta":0.726,"Austria":0.721,"Germany":0.711,"Luxembourg":0.701,
 "Finland":0.697,"Slovenia":0.678,"Slovak Republic":0.671,"Sweden":0.668,"Denmark":0.661,
 "Greece":0.651,"Spain":0.643,"Portugal":0.642,"Poland":0.635,"Netherlands":0.629,
 "Lithuania":0.627,"Estonia":0.618,"Czech Republic":0.616,"Latvia":0.597,"Cyprus":0.591,
 "Croatia":0.569,"Romania":0.559,"France":0.555,"Italy":0.547,"Bulgaria":0.537,"Belgium":0.536,
 "Switzerland":0.490,"Iceland":0.486,"Norway":0.468,"New Zealand":0.369,"Canada":0.366,
 "Australia":0.363,"United Kingdom":0.357,"South Korea":0.344,"Costa Rica":0.330,"Taiwan":0.324,
 "Japan":0.322,"Serbia":0.305,"Chile":0.302,"Mauritius":0.300,"Israel":0.300,"Argentina":0.299,
 "Uruguay":0.291,"United States":0.282,"Montenegro":0.255,"Ukraine":0.251,"Brazil":0.235,
 "North Macedonia":0.229,"South Africa":0.189,"India":0.139,
}
EU = {"Ireland","Malta","Austria","Germany","Luxembourg","Finland","Slovenia","Slovak Republic",
 "Sweden","Denmark","Greece","Spain","Portugal","Poland","Netherlands","Lithuania","Estonia",
 "Czech Republic","Latvia","Cyprus","Croatia","Romania","France","Italy","Bulgaria","Belgium"}
CAND = {"Serbia","Montenegro","Ukraine","North Macedonia"}
NEU = {"Switzerland","Iceland","Norway","New Zealand","Canada","Australia","United Kingdom",
 "South Korea","Costa Rica","Taiwan","Japan","Chile","Mauritius","Israel","Argentina","Uruguay",
 "United States","Brazil","South Africa","India"}

def snapshot():
    df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)
    latest = df[df["c_inforce"]==1].sort_values("year").drop_duplicates("cowcode", keep="last")
    latest = latest[latest["year"]>=1990].copy()   # drop 15 defunct terminal systems -> N=200
    def status(c):
        return "EU" if c in EU else ("cand" if c in CAND else ("nEU" if c in NEU else "other"))
    latest["pool"] = latest["country"].map(status)
    latest["score"] = latest["country"].map(SCORE)
    return latest

def rates(latest, col, adopted_values):
    """Return dict of raw/EU/EUw/nEU/cand rates (% adopted) for a column given the set of 'adopted' values."""
    def rate(sub):
        if len(sub)==0: return float("nan")
        return 100.0*sub[col].isin(adopted_values).sum()/len(sub)
    eu = latest[latest.pool=="EU"]
    # score-weighted within EU
    euw = 100.0*(eu.loc[eu[col].isin(adopted_values),"score"].sum())/eu["score"].sum()
    return {
        "raw": rate(latest),
        "EU": rate(eu),
        "EUw": euw,
        "nEU": rate(latest[latest.pool=="nEU"]),
        "cand": rate(latest[latest.pool=="cand"]),
    }

def fmt(d):
    return " | ".join(f"{k} {d[k]:.0f}%" for k in ["raw","EU","EUw","nEU","cand"])

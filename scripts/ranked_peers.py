"""Read the published consultation weights and resolve the ranked countries by exact name."""
from pathlib import Path

WEIGHTS = Path(__file__).resolve().parents[1] / "research/country-weights.md"

# country-weights.md label -> (code, CCP country name)
PEERS = {
    "Ireland": ("IE", "Ireland"), "Malta": ("MT", "Malta"), "Austria": ("AT", "Austria"),
    "Germany": ("DE", "Germany"), "Luxembourg": ("LU", "Luxembourg"), "Finland": ("FI", "Finland"),
    "Slovenia": ("SI", "Slovenia"), "Slovakia": ("SK", "Slovak Republic"), "Sweden": ("SE", "Sweden"),
    "Denmark": ("DK", "Denmark"), "Greece": ("GR", "Greece"), "Spain": ("ES", "Spain"),
    "Portugal": ("PT", "Portugal"), "Poland": ("PL", "Poland"), "Netherlands": ("NL", "Netherlands"),
    "Lithuania": ("LT", "Lithuania"), "Estonia": ("EE", "Estonia"), "Czech Rep.": ("CZ", "Czech Republic"),
    "Latvia": ("LV", "Latvia"), "Cyprus": ("CY", "Cyprus"), "Croatia": ("HR", "Croatia"),
    "Romania": ("RO", "Romania"), "France": ("FR", "France"), "Italy": ("IT", "Italy"),
    "Bulgaria": ("BG", "Bulgaria"), "Belgium": ("BE", "Belgium"),
    "Switzerland": ("CH", "Switzerland"), "Iceland": ("IS", "Iceland"), "Norway": ("NO", "Norway"),
    "New Zealand": ("NZ", "New Zealand"), "Canada": ("CA", "Canada"), "Australia": ("AU", "Australia"),
    "UK": ("GB", "United Kingdom"), "South Korea": ("KR", "South Korea"), "Costa Rica": ("CR", "Costa Rica"),
    "Taiwan": ("TW", "Taiwan"), "Japan": ("JP", "Japan"), "Serbia": ("RS", "Serbia"),
    "Chile": ("CL", "Chile"), "Mauritius": ("MU", "Mauritius"), "Israel": ("IL", "Israel"),
    "Argentina": ("AR", "Argentina"), "Uruguay": ("UY", "Uruguay"), "USA": ("US", "United States"),
    "Montenegro": ("ME", "Montenegro"), "Ukraine": ("UA", "Ukraine"), "Brazil": ("BR", "Brazil"),
    "N. Macedonia": ("MK", "North Macedonia"), "South Africa": ("ZA", "South Africa"), "India": ("IN", "India"),
}


def load_weights():
    peers = []
    for line in WEIGHTS.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 10 or not cells[0].isdigit():
            continue
        rank, label = int(cells[0]), cells[1]
        if label not in PEERS:
            raise ValueError(f"Unmapped country in the published ranking: {label}")
        code, name = PEERS[label]
        peers.append({"rank": rank, "label": label, "code": code, "name": name,
                      "weight": float(cells[2]), "status": cells[9]})
    if [p["rank"] for p in peers] != list(range(1, len(PEERS) + 1)) or {p["label"] for p in peers} != PEERS.keys():
        raise ValueError("The published ranking and country crosswalk do not match")
    return peers

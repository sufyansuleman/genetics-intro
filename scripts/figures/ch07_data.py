"""Make the small data files of the Chapter 7 figures from the raw downloads.

usage: python ch07_data.py RAW_DIR

The drawing scripts need only the small files. RAW_DIR holds (all read 2026-12-24)
  rs4988235.json, rs334.json      rest.ensembl.org/variation/human/ID?pops=1;population_genotypes=1 (1000 Genomes phase 3)
  lct.json, mcm6.json             rest.ensembl.org/lookup/id/ENSG00000115850 and ENSG00000076003, expand=1
  genes.json                      Ensembl overlap/region 2:135601000-136101000, protein-coding genes
  seq.txt                         Ensembl sequence 2:135851065..135851184, plus strand
  ldceu.json, ldpos.json          Ensembl LD of rs4988235 in 1000GENOMES:phase_3:CEU, and GRCh38 positions
  glad_genotypes_old_world_november_2020rev1.xlsx   UCL GLAD database
  land.json                       Natural Earth ne_50m_land (public domain)
  fly.csv                         `fly` of the R package popgenr 0.2 (Buri 1956)
  combinedmicrosats-1048.stru, rosenbergEtAl2005.coordinates.txt    Rosenberg laboratory data
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

from ch07_common import DATA, write

RAW = Path(sys.argv[1])


def load(name):
    return json.loads((RAW / name).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- 7.1 and 7.4: genotype counts
def counts(file, population):
    out = {}
    for x in load(file)["population_genotypes"]:
        if x["population"] == "1000GENOMES:phase_3:" + population:
            out["".join(sorted(x["genotype"].replace("|", "")))] = x["count"]
    return out


gbr = counts("rs4988235.json", "GBR")  # plus strand; A is the T of -13910T
write(DATA / "ch07-genotypes.csv", ["sample", "TT", "CT", "CC"],
      [["GBR", gbr.get("AA", 0), gbr.get("AG", 0), gbr.get("GG", 0)]],
      ["rs4988235 (-13910C>T), 1000 Genomes phase 3 via Ensembl; England and Scotland"])
afr = counts("rs334.json", "AFR")
rows = [["allison1954", "sickle cell trait", 12, 43], ["allison1954", "no trait", 113, 247]]
# five African samples of the 1000 Genomes (without the two of African ancestry in the Americas)
five = [counts("rs334.json", p) for p in ("ESN", "GWD", "LWK", "MSL", "YRI")]
copies = sum(sum(g * d.get(key, 0) for key, g in (("AT", 1), ("AA", 0), ("TT", 2))) for d in five)
total = sum(2 * sum(d.values()) for d in five)
assert set().union(*five) <= {"TT", "AT", "AA"}, five
minor = min("TT", "AA", key=lambda g: sum(d.get(g, 0) for d in five))
copies = sum(d.get("AT", 0) + 2 * d.get(minor, 0) for d in five)
rows.append(["1000 Genomes, five African samples", "copies of the sickle cell allele", copies, total])
write(DATA / "ch07-malaria.csv", ["source", "group", "count", "of"], rows,
      ["allison1954 Table I: children with malaria parasites", "rs334 allele count from Ensembl"])
print("GBR", gbr, "rs334 five samples", copies, total, "all AFR", afr)

# ---------------------------------------------------------------- 7.2: genes, sequence, samples, land
genes = []
for file in ("mcm6.json", "lct.json"):
    g = load(file)
    t = next(t for t in g["Transcript"] if t.get("is_canonical"))
    for e in t["Exon"]:
        genes.append([g["display_name"], t["id"], t["start"], t["end"], g["strand"], e["start"], e["end"]])
write(DATA / "ch07-lactase-genes.csv", ["gene", "transcript", "tx_start", "tx_end", "strand", "exon_start", "exon_end"],
      genes, ["GRCh38 chromosome 2, canonical transcripts, Ensembl"])

plus = (RAW / "seq.txt").read_text().strip()
assert len(plus) == 120
minus = plus[::-1].translate(str.maketrans("ACGT", "TGCA"))
# name, GRCh38 position, ancestral and new letter on the strand of LCT
VAR = [("-14010", 135851176, "G", "C"), ("-14009", 135851175, "T", "G"), ("-13915", 135851081, "T", "G"),
       ("-13910", 135851076, "C", "T"), ("-13907", 135851073, "C", "G")]
for name, pos, old, new in VAR:
    assert minus[135851184 - pos] == old, (name, minus[135851184 - pos])
write(DATA / "ch07-lactase-seq.csv", ["name", "position", "index", "old", "new", "sequence"],
      [[n, p, 135851184 - p, o, v, minus] for n, p, o, v in VAR],
      ["120 letters on the strand of LCT, from 135,851,184 down to 135,851,065 (GRCh38)"])

import openpyxl

sheet = openpyxl.load_workbook(RAW / "glad_genotypes_old_world_november_2020rev1.xlsx", data_only=True).active
table = list(sheet.iter_rows(values_only=True))[3:]
# (country, population, gene copies) as printed in the database
PICK = [("Finland", "Finns", 1876), ("Estonia", "Estonians", 628), ("Sweden", "Swedes", 784),
        ("England (Central)", "British", 1368), ("Spain", "Spanish", 1718), ("Italy", "Sardinian", 306),
        ("Italy", "Southern", 378), ("Greece", "Greeks", 120), ("Russia", "Russians (Northwest)", 298),
        ("Turkey", "Anatolian-Turks", 116), ("Iran", "Iranians", 154), ("Jordan", "Jordanian", 112),
        ("Saudi Arabia", "Arabs", 248), ("Oman", "Arabs of Northern Oman", 684),
        ("Oman", "Dhofaris Arabs of Southern Oman", 420), ("Morocco", "Berber", 154), ("Senegal", "Wolof", 138),
        ("Ghana", "Akan", 392), ("Cameroon", "Fulani", 102), ("Sudan", "Beni Amer", 154), ("Ethiopia", "Afar", 152),
        ("Ethiopia", "Somali (phenotyped)", 188), ("South Africa", "Xhosa", 218), ("India", "North", 580),
        ("India", "South", 1728), ("China", "Tibetans (Shigatse)", 572), ("China", "Northern Han", 138),
        ("Russia", "Yakuts", 110),
        ("Tanzania", "Iraqw", 52)]  # the one sample under 100 copies, to show -14010 C in East Africa
out = []
for country, pop, n in PICK:
    hit = [r for r in table if str(r[1]).strip() == country and str(r[2]).strip() == pop and r[5] == n]
    assert len(hit) >= 1, (country, pop, n, len(hit))
    r = hit[0]
    f = [v if isinstance(v, (int, float)) else None for v in r[6:11]]  # -14010 -14009 -13915 -13910 -13907
    complete = int(all(f[i] is not None for i in (0, 2, 3)))
    out.append([country, pop, round(r[3], 2), round(r[4], 2), n, *["" if v is None else round(v, 4) for v in f],
                complete, str(r[13]).strip()])
write(DATA / "ch07-lactase-samples.csv",
      ["country", "population", "lon", "lat", "copies", "f14010", "f14009", "f13915", "f13910", "f13907",
       "typed_all_regions", "reference"], out,
      ["UCL Global Lactase Persistence Association Database, genotype table of November 2020",
       "empty = not typed; typed_all_regions = -14010, -13915 and -13910 all typed"])


def thin(points, tol):
    """Douglas-Peucker."""
    if len(points) < 3:
        return points
    (x0, y0), (x1, y1) = points[0], points[-1]
    d = math.hypot(x1 - x0, y1 - y0)
    far, at = -1.0, 0
    for i in range(1, len(points) - 1):
        x, y = points[i]
        e = math.hypot(x - x0, y - y0) if d == 0 else abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / d
        if e > far:
            far, at = e, i
    if far <= tol:
        return [points[0], points[-1]]
    return thin(points[:at + 1], tol)[:-1] + thin(points[at:], tol)


sys.setrecursionlimit(20000)
land, ring_id = [], 0
for feature in load("land.json")["features"]:
    g = feature["geometry"]
    for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
        for ring in poly:
            xs, ys = [p[0] for p in ring], [p[1] for p in ring]
            if max(xs) < -26 or min(xs) > 146 or max(ys) < -38 or min(ys) > 74:
                continue
            if max(xs) - min(xs) + max(ys) - min(ys) < 2.2:
                continue
            p = [tuple(v) for v in ring]
            half = len(p) // 2
            p = thin(p[:half + 1], 0.3)[:-1] + thin(p[half:], 0.3)
            if len(p) > 3:
                ring_id += 1
                land += [[ring_id, round(x, 2), round(y, 2)] for x, y in p]
write(DATA / "ch07-land.csv", ["ring", "lon", "lat"], land, ["Natural Earth 1:50m land, thinned; public domain"])

# ---------------------------------------------------------------- 7.3: linkage disequilibrium
pos = load("ldpos.json")
LD = load("ldceu.json")
ld = sorted([pos[x["variation2"]] - 135851076, round(float(x["r2"]), 4), x["variation2"]]
            for x in LD if x["variation2"] in pos)
write(DATA / "ch07-ld.csv", ["offset_bp", "r2", "variant"], ld,
      [f"r squared with rs4988235, 1000 Genomes CEU, Ensembl; {len(LD)} returned, {len(ld)} with a position",
       "offset = GRCh38 position minus 135,851,076"])
write(DATA / "ch07-ld-genes.csv", ["gene", "start", "end", "strand"],
      [[g["external_name"], g["start"], g["end"], g["strand"]] for g in load("genes.json")],
      ["protein-coding genes, GRCh38 chromosome 2, Ensembl"])

# ---------------------------------------------------------------- 7.5: Buri
lines = (RAW / "fly.csv").read_text().split("\n")[1:]
buri = [[int(v) for v in s.split(",")] for s in lines if s.strip()]
assert len(buri) == 20 and all(sum(r) == 107 for r in buri)
write(DATA / "ch07-drift-buri.csv", ["generation", "copies", "populations"],
      [[t, i, n] for t, r in enumerate(buri) for i, n in enumerate(r)],
      ["Buri 1956, 107 populations of 16 flies; `fly` in popgenr 0.2 (CC0)"])

# ---------------------------------------------------------------- 7.6 and 7.7
L = (RAW / "combinedmicrosats-1048.stru").read_text().split("\n")
nloc = len(L[0].split())
T = [s.split() for s in L[1:] if s.strip()]
G = np.array([[int(x) for x in r[-nloc:]] for r in T])  # two rows per person
code = np.array([int(r[1]) for r in T])
name = [r[2] for r in T]
region = np.array([r[4] for r in T])
assert len({(a, b) for a, b in zip(code, name)}) == len(set(code)) == len(set(name)) == 53 and nloc == 783
coord = {}
for s in (RAW / "rosenbergEtAl2005.coordinates.txt").read_text().split("\n")[1:]:
    t = s.split()
    if len(t) >= 3:
        coord[t[0]] = (float(t[1]), float(t[2]))
pops = sorted(set(code.tolist()))
where = {p: coord[name[int(np.argmax(code == p))]] for p in pops}
reg = {p: region[int(np.argmax(code == p))] for p in pops}

# waypoint routes of Ramachandran et al. 2005 (no long sea crossings)
CAIRO, ISTANBUL, PHNOM_PENH, ANADYR, PRINCE_RUPERT = (30, 31), (41, 28), (11, 104), (64, 177), (54, -130)
ADDIS = (9, 38)


def great_circle(a, b):
    a1, o1, a2, o2 = map(math.radians, (*a, *b))
    return 6371 * math.acos(min(1.0, math.sin(a1) * math.sin(a2) + math.cos(a1) * math.cos(a2) * math.cos(o1 - o2)))


def zone(p):
    if p == 34:  # sample in northwest Africa listed with the Middle East
        return "AF"
    return {"AFRICA": "AF", "AMERICA": "AM", "OCEANIA": "OC", "EUROPE": "EU"}.get(reg[p], "AS")


def distance(a, za, b, zb):
    """Length in km of the route from a (zone za) to b (zone zb)."""
    if za == zb:
        via = []
    else:
        hubs = {"AF": [CAIRO], "EU": [ISTANBUL], "OC": [PHNOM_PENH], "AM": [PRINCE_RUPERT, ANADYR], "AS": []}
        first, last = list(hubs[za]), list(hubs[zb])[::-1]
        if "EU" in (za, zb) and "AS" in (za, zb):
            first, last = ([] if za == "EU" else first), ([] if zb == "EU" else last)
        via = first + last
    path = [a, *via, b]
    return sum(great_circle(path[i], path[i + 1]) for i in range(len(path) - 1))


# allele counts per population
freq, size = [], []
for j in range(nloc):
    g = G[:, j]
    alleles = np.unique(g[g >= 0])
    n = np.array([((code == p) & (g >= 0)).sum() for p in pops], float)
    F = np.array([[((code == p) & (g == a)).sum() for a in alleles] for p in pops], float)
    freq.append(F / n[:, None])
    size.append(np.repeat(n[:, None], len(alleles), 1))
P, N = np.hstack(freq), np.hstack(size)
locus_of = np.repeat(np.arange(nloc), [f.shape[1] for f in freq])
# unbiased expected heterozygosity, averaged over loci
sq = np.stack([(f ** 2).sum(1) for f in freq], 1)
nn = np.stack([s[:, 0] for s in size], 1)
H = np.mean((1 - sq) * nn / (nn - 1), 1)


def fst(i, j):
    """Weir and Cockerham estimate of theta for two samples of gene copies, summed over alleles and loci."""
    n1, n2, p1, p2 = N[i], N[j], P[i], P[j]
    mean = (n1 * p1 + n2 * p2) / (n1 + n2)
    msp = n1 * (p1 - mean) ** 2 + n2 * (p2 - mean) ** 2
    msg = (n1 * p1 * (1 - p1) + n2 * p2 * (1 - p2)) / (n1 + n2 - 2)
    nc = n1 + n2 - (n1 ** 2 + n2 ** 2) / (n1 + n2)
    return float((msp - msg).sum() / (msp + (nc - 1) * msg).sum())


pairs = []
for i, a in enumerate(pops):
    for j in range(i + 1, len(pops)):
        b = pops[j]
        pairs.append([a, b, round(distance(where[a], zone(a), where[b], zone(b)) / 1000, 3), round(fst(i, j), 5)])
home = {p: distance(ADDIS, "AF", where[p], zone(p)) / 1000 for p in pops}
write(DATA / "ch07-distance-pairs.csv", ["a", "b", "thousand_km", "fst"], pairs,
      ["pairs of the 53 samples (numbers as in the data file); route over land; 783 microsatellites"])
write(DATA / "ch07-distance-samples.csv", ["sample", "thousand_km_from_east_africa", "heterozygosity"],
      [[p, round(home[p], 3), round(float(H[i]), 5)] for i, p in enumerate(pops)],
      ["53 samples; unbiased expected heterozygosity, mean of 783 microsatellites"])

# comparison with the published regression (rosenberg2005, figure 6 and text)
cluster = {"AFRICA": 0, "EUROPE": 1, "MIDDLE_EAST": 1, "CENTRAL_SOUTH_ASIA": 1, "EAST_ASIA": 2, "OCEANIA": 3,
           "AMERICA": 4}
ADJACENT = {(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (0, 1), (1, 2), (2, 3), (2, 4)}
# left out there: codes of the two American samples and Maya (not plotted), and of the three not in the regression
names_by_code = {int(r[1]): r[2] for r in T}
OUT = {p for p, s in names_by_code.items() if s in ("Karitiana", "Maya", "Surui", "Hazara", "Kalash", "Uygur")}
assert len(OUT) == 6
sel = []
for a, b, d, f in pairs:
    ca, cb = sorted((cluster[reg[a]], cluster[reg[b]]))
    if a not in OUT and b not in OUT and (ca, cb) in ADJACENT:
        sel.append((d, int(ca != cb), -math.log(1 - f)))
sel = np.array(sel)
for label, cols in (("distance", [0]), ("distance and barrier", [0, 1])):
    X = np.column_stack([np.ones(len(sel))] + [sel[:, c] for c in cols])
    beta = np.linalg.lstsq(X, sel[:, 2], rcond=None)[0]
    r2 = 1 - ((sel[:, 2] - X @ beta) ** 2).sum() / ((sel[:, 2] - sel[:, 2].mean()) ** 2).sum()
    print("published subset,", label, len(sel), np.round(beta, 5), "R2", round(float(r2), 3),
          "(published 0.0032 + 0.0049 D + 0.0153 B, R2 0.729; distance only 0.690)")
same = [f for a, b, d, f in pairs if reg[a] == reg[b]]
other = [f for a, b, d, f in pairs if reg[a] != reg[b]]
print("median within region", np.median(same), len(same), "between", np.median(other), len(other))

# principal components of the people
first = slice(0, None, 2)
people = code[first]
preg = region[first]
assert (code[first] == code[1::2]).all() and len(people) == 1048
cols = []
for j in range(nloc):
    g = G[:, j]
    for a in np.unique(g[g >= 0]):
        d = (g == a).astype(float)
        d[g < 0] = np.nan
        e = d.reshape(-1, 2).mean(1)
        m = np.nanmean(e)
        if m >= 0.05:
            cols.append(np.where(np.isnan(e), m, e))
M = np.array(cols).T
SEED = 1
rng = np.random.default_rng(SEED)
sub = np.concatenate([rng.permutation(np.where(preg == r)[0])[:25] for r in sorted(set(preg))])


def pca(idx):
    X = M[idx] - M[idx].mean(0)
    U, s, _ = np.linalg.svd(X, full_matrices=False)
    share = s ** 2 / (s ** 2).sum()
    Q = U[:, :2] * s[:2]
    africa = preg[idx] == "AFRICA"
    if Q[africa, 0].mean() > 0:  # sign is arbitrary: East African side on the left
        Q[:, 0] *= -1
    if Q[preg[idx] == "OCEANIA", 1].mean() < 0:
        Q[:, 1] *= -1
    for r in sorted(set(preg)):
        print("   ", r, int((preg[idx] == r).sum()), np.round(Q[preg[idx] == r].mean(0), 2))
    return Q, share


Qa, va = pca(np.arange(len(people)))
Qb, vb = pca(sub)
b_of = {int(i): q for i, q in zip(sub, Qb)}
write(DATA / "ch07-components.csv", ["sample", "thousand_km_from_east_africa", "a1", "a2", "b1", "b2"],
      [[int(p), round(home[int(p)], 3), round(float(Qa[i, 0]), 4), round(float(Qa[i, 1]), 4),
        *([round(float(v), 4) for v in b_of[i]] if i in b_of else ["", ""])] for i, p in enumerate(people)],
      [f"one row per person; b = 25 people per region, seed {SEED}",
       f"share_a {va[0]:.4f} {va[1]:.4f}", f"share_b {vb[0]:.4f} {vb[1]:.4f}"])
print("PCA share all", np.round(va[:2] * 100, 2), "25 each", np.round(vb[:2] * 100, 2), "n", len(sub), "alleles", M.shape[1])

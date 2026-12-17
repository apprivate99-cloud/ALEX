import random, math, sys, collections
# (year, club, rating) - rating ~ Elo-style strength of that winning side (my estimate, 1800-2100)
T = [(1993,"Marseille",1880),(1994,"Milan",1990),(1995,"Ajax",1990),(1996,"Juventus",1930),(1997,"Dortmund",1850),
(1998,"Real Madrid",1870),(1999,"Man Utd",1960),(2000,"Real Madrid",1880),(2001,"Bayern",1910),(2002,"Real Madrid",1940),
(2003,"Milan",1920),(2004,"Porto",1840),(2005,"Liverpool",1840),(2006,"Barcelona",1980),(2007,"Milan",1900),
(2008,"Man Utd",1990),(2009,"Barcelona",2040),(2010,"Inter",1950),(2011,"Barcelona",2070),(2012,"Chelsea",1850),
(2013,"Bayern",2040),(2014,"Real Madrid",1990),(2015,"Barcelona",2050),(2016,"Real Madrid",1970),(2017,"Real Madrid",2010),
(2018,"Real Madrid",1980),(2019,"Liverpool",2010),(2020,"Bayern",2060),(2021,"Chelsea",1940),(2022,"Real Madrid",1960),
(2023,"Man City",2070),(2024,"Real Madrid",2000),(2025,"PSG",2010),(2026,"PSG",2000)]
def pois(r, lam):
    L, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= r.random()
        if p < L: return k
        k += 1
def match(r, a, b):
    d = (a[2]-b[2])/400
    la, lb = 1.35*10**(d*0.5), 1.35*10**(-d*0.5)
    ga, gb = pois(r, la), pois(r, lb)
    et = pens = None
    if ga == gb:
        ea, eb = pois(r, la/3), pois(r, lb/3); et = (ea, eb); ga += ea; gb += eb
        if ga == gb:
            while True:
                pa = sum(r.random() < .76 for _ in range(5)); pb = sum(r.random() < .76 for _ in range(5))
                while pa == pb: pa += r.random() < .76; pb += r.random() < .76
                pens = (pa, pb); break
    w = a if (ga > gb or (pens and pens[0] > pens[1])) else b
    return dict(a=a, b=b, ga=ga, gb=gb, et=et, pens=pens, w=w)
def tourney(seed):
    r = random.Random(seed)
    srt = sorted(T, key=lambda t: t[2]); low = srt[:4]; rest = [t for t in T if t not in low]
    r.shuffle(low); rounds = [("PLAY-IN", [match(r, low[0], low[1]), match(r, low[2], low[3])])]
    field = rest + [m["w"] for m in rounds[0][1]]; r.shuffle(field)
    for name in ("ROUND OF 32", "ROUND OF 16", "QUARTER-FINALS", "SEMI-FINALS", "FINAL"):
        ms = [match(r, field[i], field[i+1]) for i in range(0, len(field), 2)]
        rounds.append((name, ms)); field = [m["w"] for m in ms]
    return rounds
def lab(t): return f"{t[1]} {t[0]}"
def fmt(m):
    s = f'{lab(m["a"]):18s} {m["ga"]}-{m["gb"]} {lab(m["b"]):18s}'
    if m["pens"]: s += f' (pens {m["pens"][0]}-{m["pens"][1]})'
    elif m["et"]: s += ' (aet)'
    return s + f'   -> {lab(m["w"])}'
if __name__ == "__main__":
    if sys.argv[1] == "odds":
        c = collections.Counter(lab(tourney(s)[-1][1][0]["w"]) for s in range(100000, 110000))
        for k, v in c.most_common(10): print(k, v/100, "%")
    else:
        for name, ms in tourney(int(sys.argv[1])):
            print("==", name); [print("  ", fmt(m)) for m in ms]

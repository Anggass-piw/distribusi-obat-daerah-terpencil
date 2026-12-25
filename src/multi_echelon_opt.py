"""Optimasi distribusi dua eselon obat ke daerah terpencil (MILP, PuLP)."""
import math
from pathlib import Path
import pandas as pd
import pulp

ROOT = Path(__file__).resolve().parents[1]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def load_data():
    demand = pd.read_csv(ROOT / "data/puskesmas_demand.csv")
    modes = pd.read_csv(ROOT / "data/transport_modes.csv")
    return demand, modes


def solve(depot_open_limit=None):
    demand, modes = load_data()
    hubs = pd.DataFrame([{"depot": "Hub Surabaya", "lat": -7.20, "lon": 112.73},
                         {"depot": "Depot Regional Makassar", "lat": -5.13, "lon": 119.40},
                         {"depot": "Depot Regional Ambon", "lat": -3.70, "lon": 128.18},
                         {"depot": "Depot Regional Kupang", "lat": -10.16, "lon": 123.61}])
    prob = pulp.LpProblem("distribusi_obat_terpencil", pulp.LpMinimize)
    # y[d] = buka depot regional (bukan hub utama), z[p,d] = puskesmas dilayani depot d, x[p,m] = moda dipakai
    reg = [1, 2, 3]
    y = {d: pulp.LpVariable(f"buka_{d}", cat="Binary") for d in reg}
    z = {(p, d): pulp.LpVariable(f"layan_{p}_{d}", cat="Binary") for p in demand.index for d in range(len(hubs))}
    x = {(p, m): pulp.LpVariable(f"moda_{p}_{m}", cat="Binary") for p in demand.index for m in modes.index}
    depot_fixed = 25_000_000
    cost = []
    for p, row in demand.iterrows():
        for d, h in hubs.iterrows():
            km = haversine(row["lat"], row["lon"], h["lat"], h["lon"])
            inbound = km * (850 if d > 0 else 1500) * row["demand_boxes"] / 100.0  # biaya pasokan ke depot
            cost.append(inbound * z[p, d])
        for m, mode in modes.iterrows():
            km = haversine(row["lat"], row["lon"], hubs.loc[0, "lat"], hubs.loc[0, "lon"])  # jarak proxy dari hub
            cost.append((mode["fixed_cost_rp"] + mode["cost_per_km_rp"] * km * 3) * x[p, m])
    prob += pulp.lpSum(cost) + pulp.lpSum(depot_fixed * y[d] for d in reg)
    for p in demand.index:
        prob += pulp.lpSum(z[p, d] for d in range(len(hubs))) == 1
        prob += pulp.lpSum(x[p, m] for m in modes.index) == 1
        for d in reg:
            prob += z[p, d] <= y[d]
    for d in reg:
        served = pulp.lpSum(demand.loc[p, "demand_boxes"] * z[p, d] for p in demand.index)
        prob += served <= 2500 * y[d]
    for m, mode in modes.iterrows():
        boxes = pulp.lpSum(demand.loc[p, "demand_boxes"] * x[p, m] for p in demand.index)
        prob += boxes <= mode["capacity_boxes"] * mode["max_trips"]
    cold = demand[demand["cold_chain_required"] == 1].index
    for p in cold:
        for m, mode in modes.iterrows():
            if mode["cold_chain_capable"] == 0:
                prob += x[p, m] == 0
    prob += pulp.lpSum(y[d] for d in reg) <= (depot_open_limit if depot_open_limit is not None else 3)
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    assignment = []
    for p, row in demand.iterrows():
        d = max(range(len(hubs)), key=lambda dd: pulp.value(z[p, dd]) or 0.0)
        m = max(range(len(modes)), key=lambda mm: pulp.value(x[p, mm]) or 0.0)
        assignment.append({"puskesmas": row["puskesmas"], "region": row["region"], "depot": hubs.loc[d, "depot"],
                           "moda": modes.loc[m, "mode"], "demand_boxes": int(row["demand_boxes"]),
                           "cold_chain": bool(row["cold_chain_required"]), "urgent": bool(row["urgent"])})
    opened = [hubs.loc[d, "depot"] for d in reg if (pulp.value(y[d]) or 0) > 0.5]
    return {"status": pulp.LpStatus[prob.status], "total_cost_rp": round(float(pulp.value(prob.objective) or 0.0), 0),
            "opened_depots": opened, "assignment": pd.DataFrame(assignment), "modes": modes, "demand": demand, "hubs": hubs}


if __name__ == "__main__":
    res = solve()
    print("status:", res["status"], "| biaya total: Rp", f"{res['total_cost_rp']:,.0f}".replace(",", "."))
    print("depot regional terbuka:", res["opened_depots"])
    print(res["assignment"].to_string(index=False))

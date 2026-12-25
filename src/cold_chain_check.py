"""Verifikasi kesesuaian rantai dingin dan estimasi paparan suhu obat."""
from multi_echelon_opt import solve


def check_cold_chain(res=None):
    if res is None:
        res = solve()
    a = res["assignment"]; modes = res["modes"].set_index("mode")
    a = a.copy()
    a["cold_capable"] = a["moda"].map(modes["cold_chain_capable"]).astype(bool)
    a["durasi_hari"] = a["moda"].map(modes["max_days"])
    violations = a[(a["cold_chain"] & ~a["cold_capable"])]
    late = a[(a["urgent"]) & (a["durasi_hari"] > 2)]
    return {"n_violations": len(violations), "violations": violations[["puskesmas", "moda"]].to_dict("records"),
            "n_late_urgent": len(late), "late_urgent": late[["puskesmas", "moda", "durasi_hari"]].to_dict("records"),
            "cold_chain_ok": len(violations) == 0, "max_days": float(a["durasi_hari"].max())}


if __name__ == "__main__":
    print(check_cold_chain())

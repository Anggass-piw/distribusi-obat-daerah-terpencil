"""Cetak rencana pengiriman obat per depot dan moda."""
from multi_echelon_opt import solve
from cold_chain_check import check_cold_chain


def build_plan(res=None):
    res = solve() if res is None else res
    a = res["assignment"]
    plan = a.groupby(["depot", "moda"]).agg(jumlah_puskesmas=("puskesmas", "count"),
                                           total_boxes=("demand_boxes", "sum"),
                                           ada_rantai_dingin=("cold_chain", "any")).reset_index()
    return plan, res


if __name__ == "__main__":
    plan, res = build_plan()
    print("RENCANA DISPATCH OBAT DAERAH TERPENCIL")
    print(plan.to_string(index=False))
    check = check_cold_chain(res)
    print("validasi rantai dingin:", "OK" if check["cold_chain_ok"] else "GAGAL", "| pelanggaran:", check["n_violations"],
          "| urgensi terlambat:", check["n_late_urgent"])
    print("total biaya (Rp):", f"{res['total_cost_rp']:,.0f}".replace(",", "."))

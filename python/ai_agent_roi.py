"""AI Agent Cost & ROI — synthetic demo data and calculations."""
import random

random.seed(42)

AGENTS = [
    ("Support Resolver", "Support"), ("Refund Handler", "Support"),
    ("Lead Qualifier", "Sales"), ("Outreach Writer", "Sales"),
    ("Invoice Checker", "Finance"), ("Report Builder", "Finance"),
    ("Order Tracker", "Operations"), ("Doc Summariser", "Operations"),
]

def simulate(months=12):
    rows = []
    for name, dept in AGENTS:
        quality = random.uniform(0.85, 1.25)  # some agents lose money
        for m in range(1, months + 1):
            tasks = random.randint(800, 4000)
            ai_cost = tasks * random.uniform(0.35, 0.80)
            saved = tasks * random.uniform(1.2, 2.4) * quality
            errors = int(tasks * random.uniform(0.01, 0.09))
            rework = errors * random.uniform(6, 14)
            rows.append(dict(agent=name, department=dept, month=m, tasks=tasks,
                             ai_cost=round(ai_cost, 2), saved=round(saved, 2),
                             errors=errors, rework=round(rework, 2)))
    return rows

def summarise(rows):
    cost = sum(r["ai_cost"] for r in rows)
    saved = sum(r["saved"] for r in rows)
    rework = sum(r["rework"] for r in rows)
    net = saved - cost - rework
    print(f"AI cost ${cost:,.0f} | Saved ${saved:,.0f} | Rework ${rework:,.0f}")
    print(f"Net value ${net:,.0f} | ROI {100 * net / cost:.0f}% (demo data)")

if __name__ == "__main__":
    summarise(simulate())

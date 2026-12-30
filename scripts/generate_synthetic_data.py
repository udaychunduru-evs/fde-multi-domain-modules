#!/usr/bin/env python3
import csv, random
from datetime import date, timedelta
from pathlib import Path
random.seed(23)
out=Path(__file__).resolve().parents[1]/"data"/"synthetic"
out.mkdir(parents=True,exist_ok=True)
with (out/"synthetic_operational_events.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["record_id","entity_id","event_date","event_type","status","duration_minutes","channel","synthetic_flag"])
    start=date(2026,1,1); types=["created","reviewed","pending","completed","cancelled","exception"]
    for i in range(1,3001):
        d=start+timedelta(days=random.randrange(120)); typ=random.choice(types)
        w.writerow([f"REC{i:05d}",f"ENT{random.randrange(1,501):04d}",d.isoformat(),typ,random.choice(["open","in_progress","closed","on_hold"]),max(1,int(random.gauss(42,18))),random.choice(["web","branch","phone","app"]),"SYNTHETIC-DATA"])
with (out/"synthetic_kpi_daily.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["date","volume","completed","exceptions","avg_cycle_time_min","synthetic_flag"])
    start=date(2026,1,1)
    for i in range(120):
        d=start+timedelta(days=i); vol=random.randint(80,180); comp=int(vol*random.uniform(.72,.94)); exc=int(vol*random.uniform(.02,.12))
        w.writerow([d.isoformat(),vol,comp,exc,round(random.uniform(18,85),1),"SYNTHETIC-DATA"])
with (out/"synthetic_inventory_snapshot.csv").open("w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["snapshot_date","location_id","sku_id","on_hand_units","daily_sales_units","lead_time_days","reorder_point","synthetic_flag"])
    for loc in range(1,31):
        for sku in range(1,41):
            demand=random.randint(1,18); lead=random.randint(2,18)
            w.writerow(["2026-04-30",f"LOC{loc:03d}",f"SKU{sku:04d}",random.randint(0,220),demand,lead,demand*lead,"SYNTHETIC-DATA"])
print("Synthetic practice datasets created at",out)

"""Generate synthetic healthcare claims — no real PHI."""
import random, csv, pathlib
random.seed(42)
out=pathlib.Path(__file__).parent.parent/"data"; out.mkdir(exist_ok=True)
cdt=["D1110","D0120","D2740","D2391","D4341"]; status=["PAID","DENIED","PENDING"]
with open(out/"claims_bronze.csv","w",newline="") as f:
    wr=csv.writer(f); wr.writerow(["claim_id","member_id","provider_id","cdt_code","billed","paid","status","service_date"])
    for i in range(1,2001):
        billed=round(random.uniform(50,1500),2)
        wr.writerow([f"C{i:06d}",f"M{random.randint(1,500):04d}",f"P{random.randint(1,80):03d}",
                     random.choice(cdt),billed,round(billed*random.uniform(.5,.95),2),
                     random.choice(status),f"2026-{random.randint(1,12):02d}-{random.randint(1,28):02d}"])
print("wrote", out/"claims_bronze.csv")

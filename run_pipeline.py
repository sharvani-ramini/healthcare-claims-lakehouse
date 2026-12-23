"""Bronze -> Silver -> Gold, local pandas mirror of the Databricks job."""
import pandas as pd, pathlib, hashlib
base=pathlib.Path(__file__).parent.parent
df=pd.read_csv(base/"data"/"claims_bronze.csv", parse_dates=["service_date"])
# Silver: dedupe latest per claim, validate, mask member id
df=df.sort_values("service_date").drop_duplicates("claim_id",keep="last")
df=df[(df.billed>0)&(df.paid<=df.billed)]
df["member_key"]=df.member_id.map(lambda x: hashlib.sha256(x.encode()).hexdigest()[:12])
df.drop(columns=["member_id"]).to_csv(base/"data"/"claims_silver.csv",index=False)
# Gold: utilisation + provider marts
gold=df.groupby(["provider_id","status"]).agg(claims=("claim_id","count"),billed=("billed","sum"),paid=("paid","sum")).reset_index()
gold["paid_ratio"]=(gold.paid/gold.billed).round(3)
gold.to_csv(base/"data"/"provider_utilisation_gold.csv",index=False)
print(f"silver rows={len(df)} gold rows={len(gold)} paid_ratio={df.paid.sum()/df.billed.sum():.3f}")

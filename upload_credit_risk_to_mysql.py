from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

base_dir = Path(__file__).resolve().parent.parent
csv_path = base_dir / "raw_data" / "cleaned_credit_risk.csv"

df = pd.read_csv(csv_path)

# غيّري بيانات الاتصال حسب إعدادات MySQL عندك (user, password, host, port)
engine = create_engine("mysql+pymysql://root:@localhost:3306/credit_risk_db")

df.to_sql(
    name="loans_cleaned",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=2000,
)

print("Uploaded successfully! Rows:", len(df))
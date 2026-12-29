from pathlib import Path
import numpy as np
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
raw_path = base_dir / "raw_data" / "credit_risk_dataset.csv"
out_path = base_dir / "raw_data" / "cleaned_credit_risk.csv"

df = pd.read_csv(raw_path)

# 1. إزالة التكرارات إن وجدت
df = df.drop_duplicates().copy()

# 2. معالجة القيم الشاذة الواضحة في العمر وسنوات الخبرة
df = df[(df["person_age"] >= 18) & (df["person_age"] <= 85)].copy()
df = df[(df["person_emp_length"].isna()) | ((df["person_emp_length"] >= 0) & (df["person_emp_length"] <= 50))].copy()

# 3. تعويض القيم الناقصة بالوسيط (Median) حسب فئة القرض/التصنيف
df["person_emp_length"] = df.groupby("loan_grade")["person_emp_length"].transform(
    lambda s: s.fillna(s.median())
)
df["person_emp_length"] = df["person_emp_length"].fillna(df["person_emp_length"].median())

df["loan_int_rate"] = df.groupby("loan_grade")["loan_int_rate"].transform(
    lambda s: s.fillna(s.median())
)
df["loan_int_rate"] = df["loan_int_rate"].fillna(df["loan_int_rate"].median())

# 4. إضافة ID فريد لكل قرض (مفيد جدًا لربط الجداول في MySQL وPower BI)
df.insert(0, "loan_id", np.arange(1, len(df) + 1))

# 5. هندسة المتغيرات التحليلية (Feature Engineering)
# شرائح الدخل السنوي
df["income_bracket"] = pd.cut(
    df["person_income"],
    bins=[0, 30000, 60000, 100000, 10000000],
    labels=["Low (<30K)", "Lower-Mid (30K-60K)", "Upper-Mid (60K-100K)", "High (100K+)"],
    include_lowest=True,
)

# شرائح نسبة القرض للدخل (مهمة لـ What-If Simulator)
df["loan_income_tier"] = pd.cut(
    df["loan_percent_income"],
    bins=[-0.01, 0.15, 0.30, 0.50, 2.0],
    labels=["Low (<=15%)", "Moderate (15-30%)", "High (30-50%)", "Very High (>50%)"],
)

# تقدير مبسط للخسارة المتوقعة (Expected Loss Proxy)
# LGD تقريبي 60% في حالة التعثر (loan_status == 1)
lgd = 0.60
df["estimated_loss"] = np.where(df["loan_status"] == 1, df["loan_amnt"] * lgd, 0.0)

# تصنيف مخاطر مبسط بناءً على Grade وحالة التعثر السابقة
risk_map = {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7}
df["grade_rank"] = df["loan_grade"].map(risk_map).fillna(4)

df["risk_tier"] = np.where(
    (df["grade_rank"] >= 5) | (df["cb_person_default_on_file"] == "Y"),
    "High Risk",
    np.where(df["grade_rank"] >= 3, "Medium Risk", "Low Risk"),
)

# حفظ النسخة المنظفة
df.to_csv(out_path, index=False)

print("Cleaned shape:", df.shape)
print("Default rate:", round(df["loan_status"].mean() * 100, 2), "%")
print("Total loan amount:", round(df["loan_amnt"].sum(), 2))
print("Total estimated loss:", round(df["estimated_loss"].sum(), 2))
print("Risk tier counts:\n", df["risk_tier"].value_counts())
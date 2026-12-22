
from pathlib import Path
import pandas as pd

# This script is inside integrated_outputs,
# so its parent folder is the output folder.
OUTPUT_DIR = Path(__file__).resolve().parent

DATA_FILE = OUTPUT_DIR / "integrated_dataset.csv"

if not DATA_FILE.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_FILE}"
    )

# Load integrated dataset
data = pd.read_csv(DATA_FILE, low_memory=False)

# Columns that are NOT processing conditions
metadata = {
    "ingredient", "sample", "assay", "metric", "ph",
    "condition", "n", "mean", "sd", "median", "min",
    "max", "unit", "route", "species", "common_name",
    "ncbi_taxon_id", "form", "status", "nitrogen_factor",
    "protein_pct", "commodity_factor", "moisture_pct",
    "ash_pct"
}

# Identify condition columns
condition_columns = [
    col for col in data.columns
    if col not in metadata
]

print("\nPLANT PROTEIN PROCESSING CONDITIONS AUDIT")
print("=" * 65)

print(f"Dataset rows: {len(data):,}")
print(f"Condition columns: {len(condition_columns)}")
print(f"Assays: {data['assay'].nunique()}")

results = []

# Audit conditions separately for each assay
for assay, group in data.groupby("assay"):

    print(f"\nASSAY: {assay}")
    print("-" * 55)

    available_conditions = 0

    for col in condition_columns:

        available = group[col].notna().sum()
        total = len(group)

        if available > 0:
            percentage = available / total * 100
            available_conditions += 1

            print(
                f"{col}: {available}/{total} "
                f"({percentage:.1f}%)"
            )

        results.append({
            "assay": assay,
            "condition": col,
            "available_records": available,
            "total_records": total,
            "availability_pct": round(
                available / total * 100, 2
            )
        })

    print(
        f"Conditions with available data: "
        f"{available_conditions}"
    )

# Save audit results
audit = pd.DataFrame(results)

output_file = OUTPUT_DIR / "assay_condition_audit.csv"

audit.to_csv(output_file, index=False)

print("\n" + "=" * 65)
print("CONDITION AUDIT COMPLETED")
print(f"Audit saved at: {output_file}")
print("=" * 65)

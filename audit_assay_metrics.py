
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "integrated_outputs"

data = pd.read_csv(
    OUTPUT_DIR / "integrated_dataset.csv",
    low_memory=False
)

print("\nASSAY METRIC AUDIT")
print("=" * 65)

results = []

for assay, group in data.groupby("assay"):

    print(f"\nASSAY: {assay}")
    print("-" * 50)

    for metric, metric_group in group.groupby("metric"):

        result = {
            "assay": assay,
            "metric": metric,
            "records": len(metric_group),
            "unique_samples": metric_group["sample"].nunique(),
            "unique_ingredients": metric_group["ingredient"].nunique(),
            "n_min": metric_group["n"].min(),
            "n_max": metric_group["n"].max(),
            "mean_available": metric_group["mean"].notna().sum(),
            "sd_available": metric_group["sd"].notna().sum(),
            "ph_available": metric_group["ph"].notna().sum(),
        }

        results.append(result)

        print(
            f"{metric}: records={result['records']}, "
            f"samples={result['unique_samples']}, "
            f"ingredients={result['unique_ingredients']}, "
            f"n range={result['n_min']}-{result['n_max']}"
        )

audit = pd.DataFrame(results)

output_file = OUTPUT_DIR / "assay_metric_audit.csv"

audit.to_csv(output_file, index=False)

print("\n" + "=" * 65)
print("METRIC AUDIT COMPLETED")
print(f"Saved: {output_file}")


from pathlib import Path
import pandas as pd

# ==================================================
# PLANT PROTEIN DATA INTEGRATION
# ==================================================

PROJECT_DIR = Path(__file__).resolve().parent

REQUIRED_FILES = [
    "summary.csv",
    "samples.csv",
    "ingredients.csv",
    "conditions.csv"
]


def find_data_folder():
    """Locate the folder containing all four original CSV files."""

    candidates = [PROJECT_DIR / "data"]
    candidates += list(PROJECT_DIR.rglob("data"))

    for folder in candidates:
        if folder.is_dir() and all(
            (folder / filename).exists()
            for filename in REQUIRED_FILES
        ):
            return folder

    raise FileNotFoundError(
        "Could not find a data folder containing all four CSV files."
    )


def read_csv(folder, filename):
    path = folder / filename
    df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)

    # Clean column names and text identifiers
    df.columns = df.columns.str.strip()

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].map(
            lambda x: x.strip() if isinstance(x, str) else x
        )

    return df


def require_columns(df, columns, filename):
    missing = [col for col in columns if col not in df.columns]

    if missing:
        raise ValueError(
            f"{filename} is missing required columns: {missing}"
        )


def main():

    print("\nPLANT PROTEIN DATA INTEGRATION")
    print("=" * 55)

    data_folder = find_data_folder()
    output_folder = PROJECT_DIR / "integrated_outputs"
    output_folder.mkdir(exist_ok=True)

    print(f"\nData folder: {data_folder}")

    # ----------------------------------------------
    # 1. LOAD FOUR DATASETS
    # ----------------------------------------------

    summary = read_csv(data_folder, "summary.csv")
    samples = read_csv(data_folder, "samples.csv")
    ingredients = read_csv(data_folder, "ingredients.csv")
    conditions = read_csv(data_folder, "conditions.csv")

    print("\nOriginal dataset sizes:")
    print(f"Summary:    {len(summary):,} rows")
    print(f"Samples:    {len(samples):,} rows")
    print(f"Ingredients:{len(ingredients):,} rows")
    print(f"Conditions: {len(conditions):,} rows")

    # ----------------------------------------------
    # 2. CHECK REQUIRED COLUMNS
    # ----------------------------------------------

    require_columns(
        summary,
        ["ingredient", "sample", "assay", "metric", "mean"],
        "summary.csv"
    )

    require_columns(
        samples,
        ["sample", "ingredient", "route"],
        "samples.csv"
    )

    require_columns(
        ingredients,
        ["ingredient", "species", "common_name", "form"],
        "ingredients.csv"
    )

    require_columns(
        conditions,
        ["ingredient", "sample", "assay", "setting", "value"],
        "conditions.csv"
    )

    # ----------------------------------------------
    # 3. CLEAN JOIN IDENTIFIERS
    # ----------------------------------------------

    for df in [summary, samples, ingredients, conditions]:
        for col in ["ingredient", "sample", "assay"]:
            if col in df.columns:
                df[col] = df[col].astype("string").str.strip()

    # ----------------------------------------------
    # 4. CHECK DUPLICATE MASTER IDS
    # ----------------------------------------------

    duplicate_sample_ids = samples[
        samples["sample"].duplicated(keep=False)
    ]

    duplicate_ingredient_ids = ingredients[
        ingredients["ingredient"].duplicated(keep=False)
    ]

    if not duplicate_sample_ids.empty:
        duplicate_sample_ids.to_csv(
            output_folder / "duplicate_sample_ids.csv",
            index=False
        )
        raise ValueError(
            "Duplicate sample IDs found. Check duplicate_sample_ids.csv"
        )

    if not duplicate_ingredient_ids.empty:
        duplicate_ingredient_ids.to_csv(
            output_folder / "duplicate_ingredient_ids.csv",
            index=False
        )
        raise ValueError(
            "Duplicate ingredient IDs found. Check duplicate_ingredient_ids.csv"
        )

    # ----------------------------------------------
    # 5. MATCH SUMMARY WITH SAMPLES
    # ----------------------------------------------

    sample_check = summary.merge(
        samples[["sample", "ingredient", "route"]],
        on=["sample", "ingredient"],
        how="left",
        indicator=True,
        validate="many_to_one"
    )

    unmatched_samples = sample_check[
        sample_check["_merge"] == "left_only"
    ].copy()

    sample_check.drop(columns="_merge", inplace=True)

    # ----------------------------------------------
    # 6. ADD INGREDIENT METADATA
    # ----------------------------------------------

    ingredient_check = sample_check.merge(
        ingredients,
        on="ingredient",
        how="left",
        indicator=True,
        validate="many_to_one",
        suffixes=("", "_ingredient")
    )

    unmatched_ingredients = ingredient_check[
        ingredient_check["_merge"] == "left_only"
    ].copy()

    ingredient_check.drop(columns="_merge", inplace=True)

    # ----------------------------------------------
    # 7. PREPARE CONDITIONS
    # ----------------------------------------------

    condition_keys = ["ingredient", "sample", "assay"]

    condition_data = conditions.copy()

    # Preserve the unit alongside each condition value
    if "unit" in condition_data.columns:
        condition_data["_condition_value"] = (
            condition_data["value"].astype("string").fillna("")
            + " "
            + condition_data["unit"].astype("string").fillna("")
        ).str.strip()
    else:
        condition_data["_condition_value"] = (
            condition_data["value"].astype("string").fillna("")
        )

    # Keep all distinct values if a setting occurs more than once
    def combine_values(series):
        values = list(dict.fromkeys(
            str(x) for x in series.dropna() if str(x).strip()
        ))
        return " | ".join(values)

    conditions_wide = condition_data.pivot_table(
        index=condition_keys,
        columns="setting",
        values="_condition_value",
        aggfunc=combine_values,
        dropna=False
    ).reset_index()

    conditions_wide.columns.name = None

    # ----------------------------------------------
    # 8. MERGE CONDITIONS
    # ----------------------------------------------

    final_data = ingredient_check.merge(
        conditions_wide,
        on=condition_keys,
        how="left",
        validate="many_to_one",
        suffixes=("", "_condition")
    )

    # ----------------------------------------------
    # 9. SAVE MAIN DATASET
    # ----------------------------------------------

    final_data.to_csv(
        output_folder / "integrated_dataset.csv",
        index=False
    )

    # ----------------------------------------------
    # 10. SAVE ASSAY-SPECIFIC DATASETS
    # ----------------------------------------------

    for assay_name, assay_df in final_data.groupby(
        "assay", dropna=False
    ):
        safe_name = str(assay_name).replace("/", "_")
        assay_df.to_csv(
            output_folder / f"assay_{safe_name}.csv",
            index=False
        )

    # ----------------------------------------------
    # 11. SAVE UNMATCHED RECORDS
    # ----------------------------------------------

    unmatched_samples.to_csv(
        output_folder / "unmatched_samples.csv",
        index=False
    )

    unmatched_ingredients.to_csv(
        output_folder / "unmatched_ingredients.csv",
        index=False
    )

    # ----------------------------------------------
    # 12. DATA QUALITY REPORT
    # ----------------------------------------------

    report = []

    report.append("PLANT PROTEIN DATA QUALITY REPORT")
    report.append("=" * 50)
    report.append(f"Summary rows: {len(summary)}")
    report.append(f"Sample records: {len(samples)}")
    report.append(f"Ingredient records: {len(ingredients)}")
    report.append(f"Condition records: {len(conditions)}")
    report.append(f"Integrated rows: {len(final_data)}")
    report.append(
        f"Unique samples: {final_data['sample'].nunique()}"
    )
    report.append(
        f"Unique ingredients: {final_data['ingredient'].nunique()}"
    )
    report.append(
        f"Assays: {final_data['assay'].nunique()}"
    )
    report.append(
        f"Unmatched sample records: {len(unmatched_samples)}"
    )
    report.append(
        f"Unmatched ingredient records: {len(unmatched_ingredients)}"
    )
    report.append("")
    report.append("Missing values in integrated dataset:")

    for col, count in final_data.isna().sum().items():
        report.append(f"{col}: {count}")

    report.append("")
    report.append("Assay record counts:")

    for assay, count in final_data["assay"].value_counts().items():
        report.append(f"{assay}: {count}")

    report_path = output_folder / "data_quality_report.txt"
    report_path.write_text("\n".join(report), encoding="utf-8")

    # ----------------------------------------------
    # 13. DISPLAY RESULTS
    # ----------------------------------------------

    print("\nINTEGRATION COMPLETED")
    print("=" * 55)
    print(f"Integrated rows: {len(final_data):,}")
    print(f"Unique samples: {final_data['sample'].nunique()}")
    print(f"Unique ingredients: {final_data['ingredient'].nunique()}")
    print(f"Assays: {final_data['assay'].nunique()}")
    print(f"Unmatched sample records: {len(unmatched_samples)}")
    print(f"Unmatched ingredient records: {len(unmatched_ingredients)}")

    print("\nAssay counts:")
    print(final_data["assay"].value_counts().to_string())

    print(f"\nOutput folder: {output_folder}")
    print("Please inspect data_quality_report.txt before modeling.")


if __name__ == "__main__":
    main()

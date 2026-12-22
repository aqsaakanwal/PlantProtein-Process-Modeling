# Plant Protein Process Modeling

### A Computational Research Workspace for Exploring Plant Protein Composition, Processing Conditions, and Functional Properties

<p align="center">
  <a href="https://plantprotein-process-modeling-bdhynbmmn9eqv5tzcit9ph.streamlit.app/">
    <strong>🚀 Launch Live Application</strong>
  </a>
  &nbsp; | &nbsp;
  <a href="https://github.com/aqsaakanwal/PlantProtein-Process-Modeling">
    <strong>💻 GitHub Repository</strong>
  </a>
  &nbsp; | &nbsp;
  <a href="https://doi.org/10.5281/zenodo.23548545">
    <strong>📚 Dataset DOI</strong>
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-Application-FF4B4B?logo=streamlit" alt="Streamlit">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas" alt="Pandas">
  <img src="https://img.shields.io/badge/Plotly-Interactive%20Visualization-3F4F75?logo=plotly" alt="Plotly">
  <img src="https://img.shields.io/badge/Status-Live-success" alt="Live">
  <img src="https://img.shields.io/badge/Research-Exploratory-0A7E65" alt="Research">
</p>

---

## 1. Project Overview

**Plant Protein Process Modeling** is a computational research and analytics application developed to explore relationships between plant protein ingredients, aqueous extraction routes, processing conditions, and functional properties.

The project provides an interactive environment for organizing experimental datasets, examining compositional and functional measurements, exploring assay-specific patterns, evaluating data quality, and conducting preliminary statistical modeling.

Plant protein functionality is influenced by several interconnected factors, including:

- Botanical source and ingredient characteristics.
- Protein extraction and isolation methods.
- Processing conditions and experimental settings.
- Protein composition and physicochemical properties.
- Functional characteristics such as solubility, emulsification, foaming, and gelation.

Understanding these relationships is important for developing plant-based food ingredients and evaluating their potential applications in food formulation.

This project brings structured experimental data and computational analysis into one research-oriented workspace.

## 2. Live Application

**Explore the deployed application:**

### [Launch Plant Protein Process Modeling →](https://plantprotein-process-modeling-bdhynbmmn9eqv5tzcit9ph.streamlit.app/)

The application is deployed using Streamlit Community Cloud and is accessible through a web browser.

Users can explore the available analytical sections, inspect datasets, visualize measurements, and examine preliminary statistical relationships without installing the application locally.

## 3. Research Objectives

The project has the following objectives:

1. **Data integration:** Organize ingredient, sample, assay, and processing-condition information into a consistent analytical structure.

2. **Ingredient characterization:** Explore compositional and functional differences among plant protein ingredients.

3. **Processing analysis:** Examine how extraction routes and recorded processing conditions relate to measured properties.

4. **Functional property exploration:** Investigate measurements associated with solubility, gelation, emulsification, foaming, thermal behavior, and other assays.

5. **Data quality assessment:** Identify missing measurements, methodological caveats, and differences in experimental conditions.

6. **Exploratory modeling:** Investigate preliminary statistical relationships between selected variables and functional outcomes.

7. **Research support:** Provide an accessible analytical workspace for hypothesis generation and further experimental investigation.

## 4. Dataset and Research Data

The project uses the **Data Garden Plant Protein Dataset, Release 2026.1**, produced by Data Garden, a program of Food System Innovations.

Dataset source:

- DOI: [10.5281/zenodo.23548545](https://doi.org/10.5281/zenodo.23548545)
- Dataset release: 2026.1
- Methods reference: Data Garden Methods Compendium v1.20
- Dataset license: Creative Commons Attribution 4.0 International (CC BY 4.0)

### Dataset overview

The source dataset contains:

| Dataset component | Records |
|---|---:|
| Starting ingredients | 16 |
| Samples | 36 |
| Replicate-level measurements | 2,991 |
| Summary measurements | 1,492 |
| Processing conditions | 838 |
| Extraction yields | 30 |
| Experimental caveats | 90 |
| Measurement annotations | 19 |
| Assay methods | 9 |
| Instrument curves | 702 |

These figures describe the source dataset release, not the number of independent biological replicates.

### Ingredient and extraction information

The dataset includes:

- 10 starting materials processed through up to three aqueous extraction routes.
- 6 commercial protein isolates that were hydrated as supplied.
- Anonymized ingredient and sample identifiers.
- Compositional and functional measurements collected under documented protocols.

The extraction routes include:

| Code | Processing route |
|---|---|
| IPI | Isoelectric precipitation |
| MPI | Micellar isolation |
| MEM | Membrane concentration |
| HYD | Commercial isolate hydrated as supplied |

Not every sample has every assay measurement. The dataset provides annotations explaining measurements that were not performed or did not produce a result.

### Important dataset characteristics

The dataset documentation specifies that:

- Replicates are technical replicates.
- Solubility measurements represent a pH series from pH 4 to 8.
- Missing measurements are documented in the annotations table.
- Some emulsion capacity and emulsion stability measurements were generated using earlier procedures.
- Actual sample-specific experimental settings are recorded in the conditions table.
- Ingredient and supplier identities are anonymized.

These characteristics are considered when interpreting analytical results.

## 5. Application Features

The application is organized into research-focused analytical sections.

### 5.1 Overview

Provides a starting point for exploring the research workspace, its analytical scope, and selected visual summaries.

### 5.2 Experiment Studio

Provides an interactive space for exploring experimental scenarios and organizing hypothetical processing settings.

Scenario-based outputs should be interpreted as exploratory rather than as experimentally validated results.

### 5.3 Data Explorer

Supports inspection and exploration of structured datasets.

Key capabilities include:

- Loading the integrated dataset.
- Uploading CSV data for exploration.
- Inspecting variables and observations.
- Filtering and examining available records.
- Exploring ingredient, sample, and assay information.

### 5.4 Regression Modeling

Provides an exploratory statistical modeling environment for examining relationships between selected input variables and target measurements.

The purpose is preliminary investigation, not establishing validated predictive performance.

Results should be interpreted cautiously because of the limited dataset size, technical replicate structure, and assay-specific methodological differences.

### 5.5 Data Quality

Provides a dedicated space for understanding experimental data limitations.

It incorporates documented information about:

- Missing measurements.
- Assay-specific annotations.
- Methodological differences.
- Experimental caveats.
- Measurement comparability.

This section is particularly important for avoiding misleading comparisons.

### 5.6 Functional Properties

Supports the exploration of measured functional characteristics across available assays.

The source dataset includes measurements associated with:

- Solubility (SOL)
- Gelation (GEL)
- Emulsion capacity (EC)
- Emulsion stability (ES)
- Foaming properties (FOAM)
- Dynamic light scattering (DLS)
- Differential scanning calorimetry (DSC)
- Composition and moisture-related measurements (MASH)
- Protein-related measurements (LECO)

The availability of individual measurements varies by sample and assay.

### 5.7 Research Insights

Provides a research-oriented view of selected patterns and relationships that can support further investigation and hypothesis development.

Visual patterns should not automatically be interpreted as causal relationships.

## 6. Data Processing and Integration Pipeline

A central component of the project is the custom Python integration script:

`integrate_data.py`

The script organizes source tables into a consolidated analytical dataset.

### Integration workflow

1. Locate the relevant source CSV files.
2. Load ingredient, sample, summary, and processing-condition tables.
3. Standardize column names and remove unnecessary whitespace.
4. Validate required columns and identifier consistency.
5. Check for duplicate ingredient and sample identifiers.
6. Join summary measurements with sample information.
7. Integrate ingredient metadata.
8. Reshape processing conditions into an analytical structure.
9. Merge relevant condition information.
10. Generate assay-specific datasets and data quality reports.

### Integration results

The completed integration workflow reported:

| Integration check | Result |
|---|---:|
| Summary records processed | 1,492 |
| Sample records | 36 |
| Ingredient records | 16 |
| Processing-condition records | 838 |
| Integrated records | 1,492 |
| Unique samples | 36 |
| Unique ingredients | 16 |
| Assays represented | 9 |
| Unmatched sample records | 0 |
| Unmatched ingredient records | 0 |

These results describe the integration checks performed on the current source tables. They do not establish that every assay measurement is comparable across samples.

### Generated outputs

The pipeline generates:

- `integrated_dataset.csv`
- Assay-specific CSV files
- `unmatched_samples.csv`
- `unmatched_ingredients.csv`
- `data_quality_report.txt`

Additional audit scripts support examination of assay conditions and metric coverage.

## 7. Technology Stack

The application uses Python-based tools for data processing, analysis, visualization, and deployment.

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and integration |
| NumPy | Numerical operations |
| Plotly | Interactive data visualization |
| Scikit-learn | Exploratory statistical and machine-learning utilities |
| Pillow | Image processing support |
| Git | Version control |
| GitHub | Source-code hosting |
| Streamlit Community Cloud | Application deployment |

## 8. Repository Structure

```text
PlantProtein-Process-Modeling/
│
├── app.py
│   └── Main Streamlit application
│
├── integrate_data.py
│   └── Data integration and preprocessing pipeline
│
├── audit_assay_metrics.py
│   └── Assay and metric coverage auditing
│
├── plant_protein_sample.csv
│   └── Sample CSV dataset
│
├── requirements.txt
│   └── Python dependencies
│
├── .gitignore
│   └── Excludes unnecessary local files
│
├── datagarden-2026.1/
│   ├── README.md
│   ├── CITATION.cff
│   ├── LICENSE.txt
│   ├── manifest.json
│   ├── data_dictionary.csv
│   │
│   └── tables/
│       ├── ingredients.csv
│       ├── samples.csv
│       ├── values.csv
│       ├── summary.csv
│       ├── conditions.csv
│       ├── annotations.csv
│       ├── caveats.csv
│       ├── methods.csv
│       ├── metrics.csv
│       ├── yields.csv
│       └── additional assay tables
│
└── integrated_outputs/
    ├── integrated_dataset.csv
    ├── assay_SOL.csv
    ├── assay_GEL.csv
    ├── assay_EC.csv
    ├── assay

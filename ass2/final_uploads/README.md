# VISTA Transport Efficiency Analysis

This repository contains code for analysing transport efficiency patterns in Victorian transport data (VISTA 2023-2024). The project implements comprehensive preprocessing, machine learning models, and clustering analysis to understand transport efficiency metrics.

## Project Structure

```
.
├── vista_dataset/
│   ├── household_vista_2023_2024.csv
│   ├── journey_to_education_vista_2023_2024.csv
│   ├── journey_to_work_vista_2023_2024.csv
│   ├── person_vista_2023_2024.csv
│   ├── stops_vista_2023_2024.csv
│   └── trips_vista_2023_2024.csv
├── preprocessing/
│   └── preprocessing.ipynb
├── ml/
│   ├── random_forest/
│   │   └── random_forest_regressor.ipynb
│   └── linear_regression/
│       ├── eodpa2linr.ipynb
│       ├── eodpa2linranova.ipynb
│       └── eodpa2linrfamd.ipynb
├── clustering/
│   ├── clustering.ipynb
│   ├── generated_data/
│   └── plots/
├── other/
│   └── count_rows.ipynb
└── README.md
```

## Requirements

### Python Dependencies

Install all required packages using pip:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy
pip install kmodes  # For k-prototypes clustering
```

### Specific Package Versions

The code was developed with Python 3.12+. Key dependencies:
- pandas >= 1.5.0
- numpy >= 1.23.0
- scikit-learn >= 1.2.0
- matplotlib >= 3.6.0
- seaborn >= 0.12.0
- scipy >= 1.9.0
- kmodes >= 0.12.0

## Data Setup

1. Place all VISTA dataset CSV files in the `vista_dataset/` folder
2. Ensure the following files are present:
   - household_vista_2023_2024.csv
   - journey_to_education_vista_2023_2024.csv
   - journey_to_work_vista_2023_2024.csv
   - person_vista_2023_2024.csv
   - stops_vista_2023_2024.csv
   - trips_vista_2023_2024.csv

## Reproduction Instructions

### Step 1: Data Preprocessing

Run the preprocessing notebook to generate the analysis-ready dataset:

```bash
jupyter notebook preprocessing/preprocessing.ipynb
```

**Important**: This notebook will generate several output files:
- `general_with_all_features.csv` - Main dataset with engineered features
- `famd_ready_dataset.csv` - Dataset prepared for FAMD analysis
- `feature_metadata.csv` - Metadata describing feature types

**Required File Movements**:
After running preprocessing, move the generated files to the project root:
```bash
mv preprocessing/general_with_all_features.csv ./
mv preprocessing/famd_ready_dataset.csv ./
mv preprocessing/feature_metadata.csv ./
```

Alternatively, if files are generated in the preprocessing folder, update the file paths in subsequent notebooks.

### Key Preprocessing Steps:

1. **Data Merging**: Combines household, person, and trip data
2. **Feature Engineering**:
   - Generalised Time Efficiency (GTE) metric
   - Carbon Efficiency Index (CEI)
   - Time-based features (peak/off-peak, time of day)
   - Distance and duration bins
   - Journey composition features
3. **Data Cleaning**:
   - Removes invalid trips (zero distance/time)
   - Handles missing values
   - Winsorizes outliers within mode categories

### Step 2: Machine Learning Models

#### Random Forest Regression

Run the random forest notebook:

```bash
jupyter notebook ml/random_forest/random_forest_regressor.ipynb
```

**Prerequisites**: Requires `general_with_all_features.csv` in the project root.

**What it does**:
- Trains Random Forest models to predict GTE and CEI
- Performs hyperparameter tuning using GridSearchCV
- Generates feature importance analysis
- Computes 95% confidence intervals via bootstrapping

**Note**: This notebook is computationally intensive and may take 30+ minutes to complete.

#### Linear Regression Models

Three linear regression approaches are available:

**1. Standard Linear Regression** (`ml/linear_regression/eodpa2linr.ipynb`):
```bash
jupyter notebook ml/linear_regression/eodpa2linr.ipynb
```
- Uses Ridge and Lasso regression
- One-hot encodes categorical features
- Standardises numerical features

**2. ANOVA Feature Selection** (`ml/linear_regression/eodpa2linranova.ipynb`):
```bash
jupyter notebook ml/linear_regression/eodpa2linranova.ipynb
```
- Selects top categorical features using ANOVA F-test
- Reduces dimensionality before regression
- Useful for interpretability

**3. FAMD-based Regression** (`ml/linear_regression/eodpa2linrfamd.ipynb`):
```bash
jupyter notebook ml/linear_regression/eodpa2linrfamd.ipynb
```
- Uses FAMD (Factor Analysis of Mixed Data) components
- Requires FAMD component CSV files from clustering analysis
- Run clustering notebook first to generate these files

### Step 3: Clustering Analysis

Run the clustering notebook:

```bash
jupyter notebook clustering/clustering.ipynb
```

**Prerequisites**: Requires `famd_ready_dataset.csv` and `feature_metadata.csv` in the project root.

**What it does**:
- Performs weighted FAMD (Factor Analysis of Mixed Data)
- Detects and removes multivariate outliers using Mahalanobis distance
- Applies K-Prototypes clustering for mixed data types
- Generates visualisations and saves to `clustering/plots/`
- Creates FAMD component files for linear regression

**Generated Outputs**:
- Scree plots and variance explained charts
- Cluster profiles and centroids
- FAMD component CSV files (required for eodpa2linrfamd.ipynb)
- Visualisations saved to `clustering/plots/`

**File Movement**:
If you plan to use FAMD-based linear regression, copy the FAMD component CSV files from `clustering/generated_data/` to the project root or update paths in `eodpa2linrfamd.ipynb`.

### Step 4: Utility Notebooks

**Row Counter** (`other/count_rows.ipynb`):
```bash
jupyter notebook other/count_rows.ipynb
```
- Simple utility to check dataset row counts
- Useful for data validation

## Workflow Summary

```
1. Run preprocessing/preprocessing.ipynb
   ↓
   Generates: general_with_all_features.csv, 
              famd_ready_dataset.csv, 
              feature_metadata.csv
   ↓
2a. Run ml/random_forest/random_forest_regressor.ipynb
    (for Random Forest models)

2b. Run ml/linear_regression/eodpa2linr.ipynb
    (for standard linear regression)

2c. Run ml/linear_regression/eodpa2linranova.ipynb
    (for ANOVA feature selection)

3. Run clustering/clustering.ipynb
   ↓
   Generates: FAMD component files, plots
   ↓
4. Run ml/linear_regression/eodpa2linrfamd.ipynb
   (for FAMD-based linear regression)
```

## Key Metrics

### Generalised Time Efficiency (GTE)
A composite metric combining:
- Average velocity (70% weight)
- Moving time ratio (10% weight)
- Stops count (−20% weight)

Standardised within transport mode categories using weighted z-scores.

### Carbon Efficiency Index (CEI)
Combines GTE with carbon efficiency:
- GTE (80% weight)
- Carbon efficiency (20% weight)

Carbon efficiency measured in km/kg CO₂-e using mode-specific emission factors.

## Important Notes

### Survey Weights
All analyses use `trippoststratweight` to account for survey sampling design. This ensures results are representative of the Victorian population.

### Missing Values
- Numerical features: Imputed with median
- Categorical features: Imputed with mode

### Outlier Handling
- Winsorization: 5th to 95th percentile within mode groups
- Mahalanobis distance: α = 0.02 threshold for multivariate outliers

### Computational Requirements
- **RAM**: Minimum 8GB recommended
- **CPU**: Multi-core processor beneficial for Random Forest and clustering
- **Storage**: ~500MB for datasets and intermediate files
- **Runtime**: 
  - Preprocessing: ~5 minutes
  - Random Forest: ~30-60 minutes
  - Clustering: ~10-20 minutes
  - Linear Regression: ~2-5 minutes each

## Troubleshooting

### Common Issues

**1. FileNotFoundError when running ML notebooks**
- Solution: Ensure `general_with_all_features.csv` is in the project root
- Check file paths in the notebook (look for `pd.read_csv()` calls)

**2. FAMD regression fails with missing CSV**
- Solution: Run `clustering/clustering.ipynb` first to generate FAMD component files
- Ensure generated files are in the correct location

**3. Memory errors during Random Forest training**
- Solution: Reduce the parameter search space in GridSearchCV
- Consider using fewer cross-validation folds

**4. Import errors for kmodes**
- Solution: Install using `pip install kmodes`

**5. Singular matrix warnings in clustering**
- Solution: The code handles this automatically with regularisation
- If persistent, try reducing the number of features

## Output Files

After running all notebooks, you should have:
- `general_with_all_features.csv` - Main analysis dataset
- `famd_ready_dataset.csv` - Clustering-ready dataset
- `feature_metadata.csv` - Feature type information
- Various FAMD component CSV files (in clustering/generated_data/)
- Plots and visualisations (in clustering/plots/)

## Citation

If using this code, please cite the VISTA dataset:
> Department of Transport and Planning, Victorian Government. (2024). 
> Victorian Integrated Survey of Travel and Activity (VISTA) 2023-2024.

## Authors

- Daniel Zhang
- Garv Shah
- Yuzheng Li
- Zhukun He

## License

This code is provided for academic and research purposes.

## Acknowledgments

AI tools (Gemini, ChatGPT, Perplexity) were used to assist with code development. 
All code has been reviewed and adapted for this project.

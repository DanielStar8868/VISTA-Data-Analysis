# COMP20008-2025-SM2
Repository for Elements of Data Processing at the University of Melbourne, 2025, Semester 2

This project processes the VISTA 2023–2024 travel survey data, cleans it, engineers features, computes efficiency metrics, and prepares a dataset for clustering and analysis. Multiple scripts are used for different steps in the workflow.

1. Preproccessing
   Preprocessing_v4.ipynb
     Cleans and prepares the raw VISTA datasets for analysis by performing the follwing operations:
       - Removes duplicate columns created during merges.
       - Combines persons, trips, and households datasets into a single table.
       - Converts columns travel time, trip distance, and cumulative distance to numeric types.
       - Removes invalid trips with missing critical values, zero travel time, or zero distance.
       - Categorizes trip modes into broader categories (Private Vehicle, Public Transport, Active, Micromobility, Other).
       - Keeps only trips with valid, mapped modes and a clean, ready-to-use dataset for feature engineering.
       - Feature engineer custom features (Generalised Time Efficiency (GTE), Composite Efficiency Index (CEI)).
       - Creates stage-composition features (transfers, distance/time share by mode).
       - Generates trip context features (peak/off-peak flags, time-of-day, distance and duration bins, CBD destination).
       - Processes person/household attributes (age category, employment, income, vehicle ownership, household size).
    Instructions:
    1. Ensure raw VISTA CSV files are in a folder called vista_dataset/.
    2. Run the script in Python 3: python 02_preprocessing.py
    3. The script will generate the cleaned and merged dataset:
       general_with_all_features.csv → full dataset with all engineered features
       famd_ready_dataset.csv → dataset ready for clustering/FAMD
       feature_metadata.csv → feature names and types

2. Correlation Method(s)
   Correlation.ipynb
     Computes Pearson and Spearman correlations between trip-level and household-level features and generates box plots for visualization.
       - Loads trip (general_with_metrics.csv), household (household_vista_2023_2024.csv), and demographic (demographics.csv) data.
       - Converts categorical income/age ranges to numeric mean values.
       - Ensures all analysis columns are numeric and drops missing values.
       - Computes pairwise correlations for trip-level features (general_efficiency, CEI, totalvehs, persinc_cat, agegroup_cat, cumdist, triptime, travtime) and household-level features (hhinc_cat, totalvehs, hhsize, totalbikes).
       - Generates box plots for each feature pair, saved as PNG files.
    Instructions:
   1. Ensure the required CSV files are in the working directory.
   2. Run the script in Python 3: python trip_household_correlation.py
   3. Results: correlation coefficients printed in console; box plots saved in the working directory.

3. Regression Method(s)
   eodpa2linr (1).ipynb, eodpa2linranova.ipynb, eodpa2linrfamd.ipynb, rf_regression.ipynb

   eodpa2logr.ipynb
     Performs linear, Ridge, and Lasso regression on engineered VISTA features to predict trip efficiency metrics.
   Instructions:
   1. Ensure general_with_metrics.csv is in the working directory.
   2. Run the notebook in Python
   3. Outputs: Model performance metrics (RMSE, R², MAE) printed to console, Top 10 predictive features for each model.
   
  eodpa2logr.ipynb
    Performs Ridge regression on FAMD (Factor Analysis of Mixed Data) components to predict trip efficiency metrics.
  Instructions:
  1. Ensure all required CSV files are in the working directory.
  2. Run the notebook in Python
  3. Outputs: Model performance metrics (RMSE, R², MAE) printed to console, 5-fold cross-validated R².

  eodpa2logr.ipynb
    Performs Ridge regression using FAMD (Factor Analysis of Mixed Data) components to predict trip-level efficiency metrics.
  Instructions:
  1. Ensure all required CSV files are in the working directory.
  2. Run the notebook in Python.
  3. Outputs include model performance metrics and top feature coefficients printed to console.

  general_with_all_features.ipynb
    Predicts trip-level efficiency metrics (general_efficiency and CEI) using a Random Forest regression model with categorical and numerical features.
  Operations:
  - Loads the main dataset (general_with_all_features.csv) containing trip, household, and demographic features.
  - Categorizes trips by time_of_day and peak periods (is_peak).
  - Defines categorical (categorical_features) and numerical (numerical_features) variables for modeling.
  - Splits data into training and test sets (80/20 split) using train_test_split.
  - Preprocesses features with ColumnTransformer:
  - StandardScaler for numerical features (empty in this case).
  - OrdinalEncoder for categorical features, handling unknown categories with unknown_value=-1.
  - Performs GridSearchCV to select the best hyperparameters for the Random Forest model (n_estimators, max_depth, min_samples_split).
  - Trains Random Forest models with the optimized hyperparameters for:
  Instructions:
  1. Ensure general_with_all_features.csv is in the working directory.
  2. Run the notebook in Python
  3. Grid search may take significant time (≈70 minutes).
     Outputs include test metrics, top feature importances, bar plots of feature influence, and bootstrapped confidence intervals.

4. Clustering Method(s)
   clustering v2 copy.ipynb
     Operations:
      Data Prep: Loads famd_ready_dataset.csv and feature_metadata.csv. Removes outliers (Mahalanobis distance, alpha=0.002), excludes composite indices (GTE, CEI), and imputes missing values.
      Global FAMD: Applies weighted FAMD (3 components selected via scree plot) to mixed numeric/categorical features for overall patterns.
      Mode-Stratified FAMD: Performs FAMD per travel mode (e.g., Private Vehicle, Public Transport; 3-5 components), comparing variance.
      Clustering: Uses K-Prototypes (k=3 globally and per mode, via elbow method) on features excluding efficiency metrics.
      Profiling: Analyzes clusters for efficiency, demographics (e.g., employment, vehicle ownership), and trip characteristics (e.g., distance, purpose).
      No-Mode Analysis: Re-runs global FAMD excluding mode and journey composition features (e.g., linkmode_cat, triptime) to assess efficiency patterns.

    Outputs:
     Visuals (./plots/): Scree plots, scatter plots (by mode/inefficiency/clusters), elbow curves.
     Data (./generated_data/): FAMD components and loadings (global, mode-specific, no-mode).
    Insights:
     Cluster profiles reveal inefficiency types (temporal, emissions, mixed), demographic trends, and trip patterns.
     No-mode analysis shows if efficiency clusters persist without mode/composition features.

Other:
  count_rows.ipynb
     Quickly explore the VISTA trips dataset to see size, trip counts, and travel mode distribution.
     Loads the trips dataset (trips_vista_2023_2024.csv).
     Counts total rows and total weighted trips.
     Calculates the percentage of private vehicle trips.
     Groups travel modes into 5 categories:
  Instructions:
    1. Put the trips CSV in vista_dataset/.
    2. Run the notebook in Python.
    3. Row count and weighted trips, private vehicle trip percentage, linkmode_cat column with simplified travel mode categories.

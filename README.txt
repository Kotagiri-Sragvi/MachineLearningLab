MachineLearningLab/
│
├── DescriptiveStatistics.py		-> Experiment 1
│
├── 01_Tooling_and_Data_Pipeline/
│   ├── Exp02_Core_Math_Libs/
│   │   ├── statistics_math     (Native implementations of Exp01)
│   │   ├── numpy               (Vectorized arrays, mean/var/std, linear algebra)
│   │   └── scipy               (Mode, distributions, statistical tests)
│   └── Exp03_ML_Data_Libs/
│       ├── pandas              (DataFrames, missing-value imputation via mean/median/mode)
│       └── matplotlib          (Boxplots, histograms, scatter plots for spread & outliers)
│
├── 02_Supervised_Learning/
│   ├── Regression/
│   │   ├── Exp04_Simple_Linear_Regression.py
│   │   │   └── Uses: mean (centroid x̄, ȳ), variance (slope & R²), MSE
│   │   └── Exp05_Multiple_Linear_Regression_HousePrice.py (sklearn)
│   │       └── Uses: Exp03 + StandardScaler (μ, σ) + MSE / R² evaluation
│   │
│   └── Classification_and_Hybrid/
│       ├── Exp06_Decision_Tree_Tuning.py (sklearn)
│       │   ├── Classification  ──► Leaf prediction via mode (majority class)
│       │   └── Regression      ──► Leaf prediction via mean; splits reduce variance
│       ├── Exp07_KNN.py (sklearn)
│       │   ├── Preprocessing   ──► StandardScaler (μ, σ) for fair Euclidean distance
│       │   └── Prediction      ──► mode (classification) / mean or median (regression)
│       └── Exp08_Logistic_Regression.py (sklearn)
│           └── Preprocessing   ──► StandardScaler (μ, σ) for gradient descent convergence
│
├── 03_Unsupervised_Learning/
│   └── Exp09_KMeans_Clustering.py
│       ├── Centroid_Update     ──► Recalculates cluster centers using mean
│       └── Objective_Function  ──► Minimizes inertia (within-cluster variance)
│
└── 04_Capstone_Evaluation/
    └── Exp10_Classification_Mini_Project/
        ├── Pipelines/          ──► Combines Exp03 + Exp06 + Exp07 + Exp08
        ├── Cross_Validation/   ──► Mean accuracy (central tendency) ± Std Dev (stability)
        └── Model_Selection/    ──► Compares bias-variance tradeoff across classifiers

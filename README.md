# 📱 Mobile Product Segmentation and Recommendation System Using Python and Machine Learning

## 📌 Project Overview

The **Mobile Product Segmentation and Recommendation System** is an end-to-end Machine Learning project that analyzes global mobile product data to identify meaningful product segments and recommend similar smartphones based on their specifications, prices, and ratings.

The project combines **Data Collection, Data Preprocessing, Exploratory Data Analysis (EDA), Unsupervised Machine Learning, and Recommendation Systems** to transform raw mobile product data into useful insights.

An interactive **Streamlit application** is developed to help users explore mobile products, compare device features, understand market segments, and discover similar smartphones through a similarity-based recommendation approach.

## 🎯 Problem Statement

The smartphone market contains a wide range of products with different brands, specifications, prices, ratings, and performance characteristics. Comparing these products manually and identifying suitable alternatives can be challenging.

This project addresses these challenges by:
- Analyzing mobile product specifications and pricing information.
- Identifying patterns and relationships between product features.
- Grouping smartphones into meaningful market segments.
- Understanding product distribution based on price and ratings.
- Recommending similar smartphones using feature similarity.
- Providing an interactive platform for product exploration and comparison.

## 🚀 Project Objectives

- Import and analyze the global mobile product dataset.
- Clean and preprocess raw mobile product information.
- Handle missing values and duplicate records.
- Perform Exploratory Data Analysis (EDA).
- Analyze brand-wise product distribution.
- Study mobile price and rating patterns.
- Identify relationships between product specifications and prices.
- Apply feature engineering and feature scaling.
- Develop a K-Means Clustering model for product segmentation.
- Analyze and interpret the identified product clusters.
- Implement a similarity-based recommendation system.
- Recommend similar smartphones using Cosine Similarity.
- Develop an interactive Streamlit application.
- Generate meaningful business insights from mobile product data.

## 🛠️ Tools and Technologies Used

### Programming and Data Analysis
- **Python:** Main programming language for data processing and application development.
- **Pandas:** Data manipulation, cleaning, and analysis.
- **NumPy:** Numerical operations and array-based calculations.

### Data Visualization
- **Matplotlib:** Statistical charts and graphical representations.
- **Seaborn:** Data distribution analysis and correlation visualization.
- **Plotly:** Interactive charts and product analysis dashboards.

### Machine Learning and Recommendation Techniques
- **Scikit-learn:** Machine Learning implementation and preprocessing.
- **K-Means Clustering:** Unsupervised learning technique for grouping mobile products.
- **Cosine Similarity:** Similarity measurement for recommending related mobile products.
- **Feature Scaling:** Standardizing numerical features before clustering.
- **Feature Encoding:** Converting categorical information into numerical representations.

### Application Development
- **Streamlit:** Development of an interactive web application.
- **Joblib:** Saving and loading trained models and processed objects.

## 📂 Project Structure

```text
Mobile_Product_Segmentation/
│
├── data/
│   ├── Global_Mobile_Reviews.csv
│   └── Cleaned_Mobile_Data.csv
│
├── models/
│   ├── clustering_model.pkl
│   ├── scaler.pkl
│   └── similarity_matrix.pkl
│
├── app.py
├── preprocessing.py
├── clustering.py
├── recommendation.py
├── requirements.txt
├── README.md
└── screenshots/
```

## 📊 Data Preprocessing

The raw mobile product dataset is prepared for analysis and Machine Learning through the following steps:

- Imported the mobile product dataset using Pandas.
- Examined dataset dimensions and column information.
- Identified missing and null values.
- Removed duplicate records.
- Handled missing values appropriately.
- Standardized column names and data formats.
- Checked numerical and categorical data types.
- Selected relevant product features.
- Encoded categorical variables.
- Applied feature scaling to numerical attributes.
- Prepared the processed dataset for clustering and recommendations.

## 📈 Exploratory Data Analysis (EDA)

Exploratory Data Analysis is performed to understand mobile product characteristics and discover patterns in the dataset.

### Dataset Analysis
- Dataset overview and structure.
- Number of mobile products and available features.
- Missing value analysis.
- Duplicate record analysis.
- Statistical summary of numerical attributes.

### Product and Brand Analysis
- Brand-wise mobile product distribution.
- Product comparison across different brands.
- Rating distribution across mobile products.
- Analysis of product specifications.

### Price Analysis
- Overall mobile price distribution.
- Price comparison across brands.
- Identification of budget and premium products.
- Analysis of price variation between products.
- Outlier detection in mobile prices.

### Feature Relationship Analysis
- Correlation heatmap.
- Relationships between product features.
- Price and rating relationship analysis.
- Comparison of product specifications.
- Identification of important product characteristics.

## ⚙️ Machine Learning Workflow

### 1. Feature Engineering and Scaling
- Selected relevant numerical and categorical product features.
- Converted categorical features into numerical representations.
- Prepared features for clustering.
- Applied feature scaling to maintain comparable feature ranges.

### 2. Product Segmentation Using K-Means Clustering

The project uses **K-Means Clustering**, an unsupervised Machine Learning technique, to group mobile products based on similarities in their selected features.

The clustering process helps identify product segments such as:
- Premium Mobiles.
- Mid-Range Mobiles.
- Budget Mobiles.
- High-Value Products.

The resulting clusters can be analyzed using product prices, ratings, and specifications to understand the characteristics of each segment.

### 3. Similarity-Based Recommendation System

A recommendation engine is developed using **Cosine Similarity** to identify mobile products with similar characteristics.

The recommendation process includes:
- Selecting a mobile product.
- Comparing its features with other products.
- Calculating similarity scores.
- Identifying products with higher similarity.
- Displaying similar mobile product recommendations.

Recommendations are based on selected product attributes such as price, ratings, and specifications.

## 📈 Key Project Features

- Mobile Product Dashboard.
- Interactive Data Visualizations.
- Dataset Overview and Exploration.
- Brand-wise Product Analysis.
- Mobile Price Analysis.
- Product Segmentation.
- Cluster Analysis.
- Similar Product Recommendations.
- Product Search Functionality.
- Product Comparison.
- Business Insights.

## 💻 Streamlit Application Development

An interactive Streamlit application is developed to make the analysis and recommendation system accessible through a user-friendly interface.

### Application Modules

**1. Home Dashboard**
- Project introduction.
- Overall mobile product summary.
- Key dataset information.

**2. Dataset Overview**
- Display dataset records.
- Explore product attributes.
- View statistical summaries.

**3. EDA Visualizations**
- Brand-wise analysis.
- Price distribution.
- Rating analysis.
- Correlation heatmap.
- Product feature relationships.

**4. Product Segmentation**
- Display mobile product clusters.
- Explore segment characteristics.
- Visualize product groups.
- Compare different market segments.

**5. Product Recommendation System**
- Search and select a mobile product.
- Find similar smartphones.
- Display recommended products.
- Compare product features and similarity.

**6. Business Insights**
- Present important analytical findings.
- Highlight product and pricing patterns.
- Summarize market segment characteristics.
- Support product comparison and discovery.

## 📊 Project Results

- Successfully cleaned and preprocessed mobile product data.
- Performed exploratory data analysis to understand product characteristics.
- Identified brand-wise and price-wise product patterns.
- Applied feature engineering and feature scaling.
- Developed a K-Means Clustering model for mobile product segmentation.
- Identified different product groups based on selected features.
- Implemented a Cosine Similarity-based recommendation system.
- Enabled similar mobile product discovery.
- Developed an interactive Streamlit application.
- Presented analytical findings through interactive visualizations.

## 💡 Business Insights and Outcomes

- Identified different mobile product segments based on their characteristics.
- Compared mobile products across brands and price categories.
- Analyzed product ratings to understand rating distributions.
- Explored relationships between prices and product specifications.
- Identified similarities between mobile devices.
- Improved product discovery through similarity-based recommendations.
- Helped users compare smartphones more efficiently.
- Provided data-driven insights for understanding mobile product categories and market positioning.

## 📦 Installation and Execution

```bash
git clone https://github.com/yourusername/mobile-product-segmentation.git

cd mobile-product-segmentation

pip install -r requirements.txt

streamlit run app.py
```

## 📋 Requirements

- Python 3.10+
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Streamlit
- Joblib

## 🎯 Future Enhancements

- Develop a Hybrid Recommendation System.
- Introduce Deep Learning-based Recommendation Techniques.
- Implement Sentiment Analysis on mobile product reviews.
- Add User Authentication.
- Improve recommendation personalization.
- Deploy the application to a cloud platform.
- Enhance product comparison and filtering capabilities.

## 🏷️ Project Domain

**Data Analytics | Machine Learning | Unsupervised Learning | Recommendation Systems | Product Analytics**

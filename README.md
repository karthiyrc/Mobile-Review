Install GitHub Mobile for Android
GitHub Mobile for Android
Navigation Menu

premkumary1205
Global_mobile_reviews
Repository navigation
Code
Issues
Pull requests
Actions
Projects
Security and quality
Insights
premkumary1205
Global_mobile_reviews
Public
premkumary1205
premkumary1205
Initial project upload
e52bed3
 · 
5 months ago
Name		
Dataset
Initial project upload
5 months ago
Documentation
Initial project upload
5 months ago
Python
Initial project upload
5 months ago
README.md
Initial project upload
5 months ago
Repository files navigation
README
📱 Mobile Product Segmentation and Recommendation System Using Python and Machine Learning
📌 Project Overview
The Mobile Product Segmentation and Recommendation System is an end-to-end Machine Learning project that analyzes mobile product data to identify meaningful market segments and recommend similar mobile devices based on their features. The project combines Data Analysis, Unsupervised Learning, and Recommendation Systems into an interactive Streamlit application.

This system helps users explore mobile products, understand different product segments, and receive personalized product recommendations using similarity-based techniques.

🎯 Problem Statement
The smartphone industry produces a massive amount of structured data, including product specifications, prices, ratings, and user reviews. However, extracting meaningful insights from this data manually is difficult.

This project aims to: - Clean and preprocess mobile product data - Perform Exploratory Data Analysis (EDA) - Segment products into meaningful clusters using Machine Learning - Recommend similar mobile products using Cosine Similarity - Build an interactive Streamlit application for visualization and recommendations

🚀 Objectives
Import and preprocess mobile product dataset
Handle missing values and duplicate records
Perform Exploratory Data Analysis (EDA)
Apply Feature Engineering and Feature Scaling
Build a K-Means Clustering model
Analyze product clusters
Develop a Similarity-Based Recommendation System
Deploy the project using Streamlit
🛠️ Technologies Used
Python
Pandas
NumPy
Scikit-learn
Matplotlib
Seaborn
Plotly
Streamlit
Cosine Similarity
K-Means Clustering
📂 Project Structure
Mobile_Product_Segmentation/
│
├── data/
│   ├── Global_Mobile_Reviews.csv
│   └── Cleaned_Mobile_Data.csv
├── models/
│   ├── clustering_model.pkl
│   ├── scaler.pkl
│   └── similarity_matrix.pkl
├── app.py
├── preprocessing.py
├── clustering.py
├── recommendation.py
├── requirements.txt
├── README.md
└── screenshots/
📊 Exploratory Data Analysis (EDA)
Dataset Overview
Missing Value Analysis
Duplicate Record Analysis
Statistical Summary
Product Rating Distribution
Brand-wise Product Analysis
Price Distribution
Correlation Heatmap
Outlier Detection
Feature Relationships
Product Comparison
⚙️ Machine Learning Workflow
Data Preprocessing
Removed duplicate records
Handled missing values
Data cleaning
Feature selection
Feature encoding
Feature scaling
Product Segmentation
The project uses K-Means Clustering to group mobile products into different market segments such as: - Premium Mobiles - Mid-range Mobiles - Budget Mobiles - High Value Products

Recommendation System
A similarity-based recommendation engine was developed using Cosine Similarity to recommend similar mobile products based on price, rating, and specifications.

📈 Features
Mobile Product Dashboard
Interactive Visualizations
Product Segmentation
Cluster Analysis
Similar Product Recommendations
Product Search
Business Insights
💻 Streamlit Application
Home Dashboard
Dataset Overview
EDA Visualizations
Cluster Visualization
Product Recommendation System
Business Insights
📊 Results
Cleaned and preprocessed dataset
Performed comprehensive EDA
Built a K-Means clustering model
Identified meaningful mobile product segments
Developed a similarity-based recommendation system
Created an interactive Streamlit application
Generated actionable business insights
💡 Business Insights
Identified mobile product categories based on price and performance.
Analyzed customer preferences using product ratings.
Recommended similar products using feature similarity.
Improved product discovery and decision-making.
📦 Installation
git clone https://github.com/yourusername/mobile-product-segmentation.git
cd mobile-product-segmentation
pip install -r requirements.txt
streamlit run app.py
📋 Requirements
Python 3.10+
pandas
numpy
matplotlib
seaborn
plotly
scikit-learn
streamlit
joblib
🎯 Future Enhancements
Hybrid Recommendation System
Deep Learning Recommendation Engine
User Authentication
Sentiment Analysis
Cloud Deployment

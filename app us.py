

import streamlit as st
import pandas as pd
import numpy as np
import joblib
from sklearn.metrics.pairwise import cosine_similarity

# ═══════════════════════════════════════════════════════════
# PAGE CONFIG
# ═══════════════════════════════════════════════════════════

st.set_page_config(
    page_title="Mobile Product Recommender",
    page_icon="📱",
    layout="wide"
)

# ═══════════════════════════════════════════════════════════
# LOAD DATA
# ═══════════════════════════════════════════════════════════

@st.cache_resource
def load_data():
    product_features = joblib.load('product_features.pkl')
    return product_features

try:
    product_features = load_data()
    data_loaded = True
except FileNotFoundError as e:
    data_loaded = False
    st.error(f"Required file not found: {e}")

# ═══════════════════════════════════════════════════════════
# RECOMMENDATION FUNCTION
# ═══════════════════════════════════════════════════════════

def recommend_by_input(target_brand, target_price, target_rating, top_n=3):
    candidates = product_features[product_features['brand'] == target_brand].copy()

    if len(candidates) == 0:
        return pd.DataFrame()

    candidate_vectors = candidates[['price_usd', 'rating']].values
    target_vector = np.array([[target_price, target_rating]])

    similarities = cosine_similarity(target_vector, candidate_vectors)[0]
    candidates['similarity_score'] = similarities

    recommendations = candidates.sort_values('similarity_score', ascending=False).head(top_n)

    return recommendations[['brand', 'model', 'price_usd', 'rating', 'similarity_score']]

# ═══════════════════════════════════════════════════════════
# PAGE CONTENT
# ═══════════════════════════════════════════════════════════

st.title("📱 Mobile Product Recommendation System")
st.markdown("Enter your preferred **brand**, **price**, and **rating** to get similar product recommendations.")
st.markdown("---")

if data_loaded:

    st.subheader("Your Preferences")

    col1, col2, col3 = st.columns(3)

    with col1:
        brand_list = sorted(product_features['brand'].unique().tolist())
        selected_brand = st.selectbox("Brand", options=brand_list)

    with col2:
        selected_price = st.number_input(
            "Preferred Price (USD)",
            min_value=0.0,
            max_value=float(product_features['price_usd'].max()) + 500,
            value=800.0,
            step=50.0
        )

    with col3:
        selected_rating = st.slider(
            "Preferred Rating",
            min_value=1.0,
            max_value=5.0,
            value=4.0,
            step=0.1
        )

    top_n = st.slider("Number of recommendations", min_value=1, max_value=10, value=3)

    st.markdown("---")

    if st.button("🔍 Find Similar Products", type="primary"):

        recommendations = recommend_by_input(
            selected_brand, selected_price, selected_rating, top_n=top_n
        )

        if len(recommendations) == 0:
            st.warning(f"No products found for brand '{selected_brand}'.")
        else:
            st.markdown("## Recommended Products")

            for idx, row in recommendations.iterrows():
                col1, col2, col3, col4 = st.columns([2, 2, 2, 2])
                with col1:
                    st.metric("Model", f"{row['brand']} {row['model']}")
                with col2:
                    st.metric("Price", f"${row['price_usd']:.2f}")
                with col3:
                    st.metric("Rating", f"{row['rating']:.2f}")
                with col4:
                    st.metric("Match Score", f"{row['similarity_score']*100:.1f}%")
                st.markdown("---")

            with st.expander("📋 View Full Table"):
                st.dataframe(recommendations)

else:
    st.info("Please make sure product_features.pkl is in the same folder as app.py.")

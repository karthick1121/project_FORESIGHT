import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns   



st.set_page_config(
    page_title="Project FORESIGHT",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Project FORESIGHT")
st.subheader("Demand Forecasting & Inventory Risk Analytics")

st.markdown("---")



@st.cache_data
def load_data():
    df = pd.read_csv("Data/processed/risk_scored_inventory.csv")
    return df

df = load_data()

st.success("✅ Dataset Loaded Successfully!")



st.header("📄 Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)



st.markdown("---")
st.header("📊 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Total Revenue", f"${df['Revenue'].sum():,.2f}")

with col3:
    st.metric("Average Units Sold", round(df["Units Sold"].mean(), 2))

with col4:
    st.metric("Average Price", f"${df['Price'].mean():.2f}")



st.markdown("---")
st.header("📦 Inventory Status Distribution")

inventory_counts = df["Inventory_Status"].value_counts()

fig, ax = plt.subplots(figsize=(8,5))

inventory_counts.plot(
    kind="bar",
    ax=ax,
    color=["green", "orange", "red"]
)

ax.set_xlabel("Inventory Status")
ax.set_ylabel("Count")
ax.set_title("Inventory Status Overview")

st.pyplot(fig)



st.markdown("---")
st.header("💰 Revenue by Category")

category_revenue = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10,5))

category_revenue.plot(
    kind="bar",
    ax=ax,
    color="skyblue"
)

ax.set_xlabel("Category")
ax.set_ylabel("Total Revenue")
ax.set_title("Revenue by Product Category")

plt.xticks(rotation=45)

st.pyplot(fig)



st.markdown("---")
st.header("🌍 Region-wise Revenue")

region_revenue = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(8,5))

region_revenue.plot(
    kind="bar",
    ax=ax,
    color="orange"
)

ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue")
ax.set_title("Revenue by Region")

plt.xticks(rotation=0)

st.pyplot(fig)



st.markdown("---")
st.header("📈 Demand Forecast vs Units Sold")

fig, ax = plt.subplots(figsize=(10,5))

ax.scatter(
    df["Demand Forecast"],
    df["Units Sold"],
    alpha=0.5
)

ax.set_xlabel("Demand Forecast")
ax.set_ylabel("Units Sold")
ax.set_title("Demand Forecast vs Units Sold")

st.pyplot(fig)



st.markdown("---")
st.header("🏆 Top 10 Highest Revenue Products")

top_products = df.nlargest(10, "Revenue")

st.dataframe(
    top_products,
    use_container_width=True
)



st.markdown("---")
st.header("📥 Download Dataset")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Processed Dataset",
    data=csv,
    file_name="risk_scored_inventory.csv",
    mime="text/csv"
)



st.markdown("---")

st.markdown(
    """
    ### ✅ Project FORESIGHT
    
    **Retail Demand Forecasting & Inventory Risk Analytics**
    
    Developed using:
    - Python
    - Pandas
    - Matplotlib
    - Scikit-learn
    - Streamlit
    """
)

    
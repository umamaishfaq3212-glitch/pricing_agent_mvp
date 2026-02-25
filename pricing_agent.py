import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("AI Pricing & Profit Optimization Agent")
st.subheader("Mathematical Pricing Decision System for Small Businesses")

st.markdown("This agent calculates the optimal price that maximizes profit using a linear demand model.")

# -----------------------------
# User Inputs
# -----------------------------
cost = st.number_input("Enter Cost per Unit (PKR)", min_value=0.0, value=1000.0)
a = st.number_input("Enter Base Demand (a)", min_value=0.0, value=500.0)
b = st.number_input("Enter Price Sensitivity (b)", min_value=0.0, value=0.1)

st.markdown("---")

if st.button("Calculate Optimal Price"):

    # Price range for analysis
    prices = np.linspace(cost, cost*5, 200)

    # Demand function: D(p) = a - b*p
    demand = a - b * prices

    # Remove negative demand values
    demand = np.maximum(demand, 0)

    # Profit function: (p - cost) * demand
    profit = (prices - cost) * demand

    # Find optimal price
    max_profit_index = np.argmax(profit)
    optimal_price = prices[max_profit_index]
    max_profit = profit[max_profit_index]
    optimal_demand = demand[max_profit_index]

    # Display Results
    st.success("Optimal Pricing Recommendation")
    st.write(f"Optimal Price: {optimal_price:.2f} PKR")
    st.write(f"Expected Demand at Optimal Price: {optimal_demand:.2f} units")
    st.write(f"Maximum Profit: {max_profit:.2f} PKR")

    st.markdown("---")

    # Plot Profit Curve
    st.subheader("Profit vs Price Graph")

    fig, ax = plt.subplots()
    ax.plot(prices, profit)
    ax.set_xlabel("Price (PKR)")
    ax.set_ylabel("Profit (PKR)")
    ax.set_title("Profit Maximization Curve")
    ax.axvline(optimal_price)
    st.pyplot(fig)

    st.markdown("The peak of the curve represents the profit-maximizing price.")
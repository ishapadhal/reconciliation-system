import streamlit as st
import json
from data_generator import generate_platform_transactions, generate_bank_settlements
from reconcile import reconcile_transactions

st.set_page_config(page_title="Reconciliation System", layout="wide")

st.title("💳 Payments Reconciliation System")

st.markdown("Detect mismatches between platform transactions and bank settlements.")

# --- Generate Data ---
if st.button("Generate Data"):
    st.session_state.transactions = generate_platform_transactions(20)
    st.session_state.settlements = generate_bank_settlements(st.session_state.transactions)

# --- Display Data ---
if "transactions" in st.session_state:
    st.subheader("📄 Platform Transactions")
    st.json(st.session_state.transactions)

if "settlements" in st.session_state:
    st.subheader("🏦 Bank Settlements")
    st.json(st.session_state.settlements)

# --- Run Reconciliation ---
if st.button("Run Reconciliation"):
    if "transactions" in st.session_state and "settlements" in st.session_state:
        result = reconcile_transactions(
            st.session_state.transactions,
            st.session_state.settlements
        )

        st.subheader("📊 Reconciliation Result")

        st.json(result)

        st.success("✅ Reconciliation completed successfully!")

    else:
        st.error("⚠️ Please generate data first!")
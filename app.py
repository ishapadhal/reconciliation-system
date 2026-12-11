
import streamlit as st
import pandas as pd
import plotly.express as px

from data_generator import (
    generate_platform_transactions,
    generate_bank_settlements
)
from reconcile import reconcile_transactions


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="ReconPro",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1220;
    color: #F8FAFC;
}

[data-testid="stAppViewContainer"] {
    background-color: #0B1220;
}

[data-testid="stHeader"] {
    background-color: #0B1220;
}

.block-container {
    padding-top: 2rem;
    max-width: 1400px;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

h1, h2, h3, h4 {
    color: #F8FAFC !important;
}

p, label, .stMarkdown {
    color: #CBD5E1;
}

[data-testid="stMetric"] {
    background-color: #17243A;
    border: 1px solid #26364D;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
}

[data-testid="stMetricValue"] {
    color: #F8FAFC !important;
}

.stButton > button {
    background-color: #3B82F6;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    min-height: 42px;
}

.stButton > button:hover {
    background-color: #2563EB;
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #26364D;
    border-radius: 10px;
}

.kpi-card {
    background: linear-gradient(145deg, #17243A, #1E304B);
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #2B405C;
    min-height: 125px;
}

.kpi-title {
    color: #94A3B8;
    font-size: 14px;
    margin-bottom: 12px;
}

.kpi-value {
    color: #F8FAFC;
    font-size: 30px;
    font-weight: 700;
}

.kpi-subtitle {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 5px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_summary():
    result = st.session_state.get("result", {})

    if isinstance(result, dict):
        return result.get("summary", result)

    return {}


def get_issues():
    result = st.session_state.get("result", {})

    if isinstance(result, dict):
        issues = result.get("issues", [])
        return issues if isinstance(issues, list) else []

    return []


def get_transactions_df():
    return pd.DataFrame(
        st.session_state.get("transactions", [])
    )


def get_settlements_df():
    return pd.DataFrame(
        st.session_state.get("settlements", [])
    )


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.title("💳 ReconPro")

    st.caption("PAYMENT OPERATIONS")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Transactions",
            "Reconciliation",
            "Exceptions",
            "Reports"
        ]
    )

    st.divider()

    st.caption("Payment Reconciliation System")


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.title("Dashboard")

    st.caption("Financial operations overview")

    summary = get_summary()

    total = summary.get("total_transactions", 0)
    matched = summary.get("matched", 0)
    mismatched = summary.get("mismatched", 0)

    pending = max(total - matched, 0)

    # KPI CARDS

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Transactions</div>
            <div class="kpi-value">{total}</div>
            <div class="kpi-subtitle">Platform records</div>
        </div>
        """, unsafe_allow_html=True)

    with k2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Matched</div>
            <div class="kpi-value" style="color:#34D399">
                {matched}
            </div>
            <div class="kpi-subtitle">Successfully reconciled</div>
        </div>
        """, unsafe_allow_html=True)

    with k3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Mismatched</div>
            <div class="kpi-value" style="color:#F87171">
                {mismatched}
            </div>
            <div class="kpi-subtitle">Require investigation</div>
        </div>
        """, unsafe_allow_html=True)

    with k4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Not Matched</div>
            <div class="kpi-value" style="color:#FBBF24">
                {pending}
            </div>
            <div class="kpi-subtitle">
                Total minus matched
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # MATCH RATE

    st.subheader("Reconciliation Health")

    match_rate = (matched / total * 100) if total else 0

    st.progress(match_rate / 100)

    st.caption(f"Match rate: {match_rate:.1f}%")

    st.divider()

    # TRANSACTION COUNTS

    transactions_df = get_transactions_df()
    settlements_df = get_settlements_df()

    if not transactions_df.empty:

        st.subheader("Transaction Overview")

        col1, col2 = st.columns(2)

        col1.metric(
            "Platform Records",
            len(transactions_df)
        )

        col2.metric(
            "Bank Settlements",
            len(settlements_df)
        )

        st.divider()

        # CHARTS

        issues = get_issues()
        issues_df = pd.DataFrame(issues)

        chart1, chart2 = st.columns(2)

        with chart1:

            st.subheader("Reconciliation Summary")

            chart_data = pd.DataFrame({
                "Status": ["Matched", "Mismatched"],
                "Count": [matched, mismatched]
            })

            if chart_data["Count"].sum() > 0:

                fig = px.pie(
                    chart_data,
                    names="Status",
                    values="Count",
                    hole=0.55,
                    color="Status",
                    color_discrete_map={
                        "Matched": "#34D399",
                        "Mismatched": "#F87171"
                    }
                )

                fig.update_layout(
                    paper_bgcolor="#0B1220",
                    plot_bgcolor="#0B1220",
                    font_color="#F8FAFC",
                    legend_title_text=""
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.info("Run reconciliation to view the chart.")

        with chart2:

            st.subheader("Exception Breakdown")

            if (
                not issues_df.empty
                and "type" in issues_df.columns
            ):

                issue_counts = (
                    issues_df["type"]
                    .value_counts()
                    .reset_index()
                )

                issue_counts.columns = [
                    "Issue Type",
                    "Count"
                ]

                fig = px.bar(
                    issue_counts,
                    x="Issue Type",
                    y="Count",
                    text="Count"
                )

                fig.update_traces(
                    marker_color="#3B82F6",
                    textposition="outside"
                )

                fig.update_layout(
                    paper_bgcolor="#0B1220",
                    plot_bgcolor="#0B1220",
                    font_color="#F8FAFC",
                    xaxis_title="",
                    yaxis_title="Number of Issues"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:
                st.info("No exception data available.")

        st.divider()

        # RECENT TRANSACTIONS

        st.subheader("Recent Platform Transactions")

        st.dataframe(
            transactions_df.head(5),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "Generate data from the Reconciliation page "
            "to view dashboard analytics."
        )


# =====================================================
# TRANSACTIONS
# =====================================================

elif page == "Transactions":

    st.title("Transaction Management")

    st.caption("View and search payment records")

    if "transactions" not in st.session_state:

        st.info(
            "Please generate data from the Reconciliation page."
        )

    else:

        transactions_df = get_transactions_df()
        settlements_df = get_settlements_df()

        search = st.text_input(
            "Search Transaction",
            placeholder="Enter transaction ID..."
        )

        if search:

            if "transaction_id" in transactions_df.columns:

                transactions_df = transactions_df[
                    transactions_df["transaction_id"]
                    .astype(str)
                    .str.contains(
                        search,
                        case=False,
                        na=False
                    )
                ]

            if "transaction_id" in settlements_df.columns:

                settlements_df = settlements_df[
                    settlements_df["transaction_id"]
                    .astype(str)
                    .str.contains(
                        search,
                        case=False,
                        na=False
                    )
                ]

        st.subheader("Platform Transactions")

        st.dataframe(
            transactions_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Records displayed: {len(transactions_df)}"
        )

        st.divider()

        st.subheader("Bank Settlements")

        st.dataframe(
            settlements_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Records displayed: {len(settlements_df)}"
        )


# =====================================================
# RECONCILIATION
# =====================================================

elif page == "Reconciliation":

    st.title("Payment Reconciliation")

    st.caption(
        "Compare platform transactions against bank settlements"
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "Generate New Data",
            use_container_width=True
        ):

            st.session_state.transactions = (
                generate_platform_transactions(20)
            )

            st.session_state.settlements = (
                generate_bank_settlements(
                    st.session_state.transactions
                )
            )

            st.session_state.pop("result", None)

            st.success(
                "New transaction data generated!"
            )

    with col2:

        if st.button(
            "Run Reconciliation",
            use_container_width=True
        ):

            if (
                "transactions" in st.session_state
                and "settlements" in st.session_state
            ):

                with st.spinner(
                    "Reconciling transactions..."
                ):

                    st.session_state.result = (
                        reconcile_transactions(
                            st.session_state.transactions,
                            st.session_state.settlements
                        )
                    )

                st.success(
                    "Reconciliation completed successfully!"
                )

            else:

                st.warning(
                    "Please generate data first."
                )

    if "transactions" in st.session_state:

        st.divider()

        st.subheader("Generated Data")

        c1, c2 = st.columns(2)

        c1.metric(
            "Platform Transactions",
            len(st.session_state.transactions)
        )

        c2.metric(
            "Bank Settlements",
            len(st.session_state.settlements)
        )

    if "result" in st.session_state:

        summary = get_summary()
        issues = get_issues()

        st.divider()

        st.subheader("Reconciliation Results")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Transactions",
            summary.get("total_transactions", 0)
        )

        c2.metric(
            "Matched",
            summary.get("matched", 0)
        )

        c3.metric(
            "Mismatched",
            summary.get("mismatched", 0)
        )

        if issues:

            st.subheader("Detected Issues")

            st.dataframe(
                pd.DataFrame(issues),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success("No detailed issues detected.")


# =====================================================
# EXCEPTIONS
# =====================================================

elif page == "Exceptions":

    st.title("Exception Management")

    st.caption("Investigate reconciliation issues")

    if "result" not in st.session_state:

        st.info(
            "Run reconciliation first to view exceptions."
        )

    else:

        issues = get_issues()

        if not issues:

            st.success(
                "No detailed exceptions available."
            )

        else:

            issues_df = pd.DataFrame(issues)

            st.subheader("Exception Summary")

            if "type" in issues_df.columns:

                issue_counts = (
                    issues_df["type"]
                    .value_counts()
                    .reset_index()
                )

                issue_counts.columns = [
                    "Issue Type",
                    "Count"
                ]

                st.dataframe(
                    issue_counts,
                    use_container_width=True,
                    hide_index=True
                )

                st.divider()

                issue_types = (
                    ["All"]
                    + sorted(
                        issues_df["type"]
                        .dropna()
                        .unique()
                        .tolist()
                    )
                )

                selected_type = st.selectbox(
                    "Filter by Issue Type",
                    issue_types
                )

                if selected_type != "All":

                    issues_df = issues_df[
                        issues_df["type"] == selected_type
                    ]

            st.subheader("Exception Records")

            st.dataframe(
                issues_df,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                f"Exceptions displayed: {len(issues_df)}"
            )


# =====================================================
# REPORTS
# =====================================================

elif page == "Reports":

    st.title("Financial Reports")

    st.caption(
        "Reconciliation reports and exports"
    )

    if "result" not in st.session_state:

        st.info(
            "Run reconciliation to generate reports."
        )

    else:

        summary = get_summary()
        issues = get_issues()

        st.subheader("Reconciliation Summary")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Transactions",
            summary.get("total_transactions", 0)
        )

        c2.metric(
            "Matched",
            summary.get("matched", 0)
        )

        c3.metric(
            "Mismatched",
            summary.get("mismatched", 0)
        )

        st.divider()

        # DOWNLOAD SUMMARY

        summary_df = pd.DataFrame([summary])

        st.download_button(
            "Download Summary CSV",
            data=summary_df.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="reconciliation_summary.csv",
            mime="text/csv",
            use_container_width=True
        )

        # DOWNLOAD EXCEPTIONS

        if issues:

            issues_df = pd.DataFrame(issues)

            st.download_button(
                "Download Exceptions CSV",
                data=issues_df.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="reconciliation_exceptions.csv",
                mime="text/csv",
                use_container_width=True
            )

        else:

            st.info(
                "No detailed exception records available."
            )

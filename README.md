# 💳 ReconPro – Payments Reconciliation System

**ReconPro** is a Python-based payment reconciliation application that automates the comparison of payment platform transactions against bank settlement records. It identifies discrepancies, detects settlement exceptions, and provides an interactive dashboard for monitoring reconciliation results.

The application helps simplify financial operations by reducing manual verification and making transaction discrepancies easier to investigate.

## 🚀 Features

- **Automated Reconciliation:** Compare platform transactions with bank settlement records.
- **Dynamic Data Generation:** Generate different transaction datasets for testing.
- **Exception Detection:** Identify missing settlements, late settlements, duplicate entries, rounding discrepancies, and orphan refunds.
- **Interactive Dashboard:** Monitor reconciliation metrics and financial operations.
- **Transaction Management:** View and search platform transactions and bank settlements.
- **Exception Management:** Analyze and filter detected reconciliation issues.
- **Data Visualization:** Interactive charts for reconciliation summaries and exception breakdowns.
- **Report Generation:** Download reconciliation summaries and exception reports in CSV format.
- **Unique Transaction IDs:** Generate unique identifiers for simulated transactions.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application and reconciliation logic |
| Streamlit | Interactive web interface |
| Pandas | Data processing and manipulation |
| Plotly | Interactive data visualization |
| Random | Simulated transaction data generation |
| UUID | Unique transaction identifiers |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
reconciliation-system/
│
├── app.py                  # Main Streamlit application
├── data_generator.py       # Generates transactions and settlements
├── reconcile.py            # Core reconciliation engine
├── main.py                 # Additional execution entry point
├── test_cases.py           # Reconciliation test cases
│
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ishapadhal/reconciliation-system.git
```

### 2. Navigate to the Project Directory

```bash
cd reconciliation-system
```

### 3. Create a Virtual Environment

Using Python:

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install streamlit pandas plotly
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🔄 How It Works

ReconPro follows a structured reconciliation workflow:

1. **Generate Platform Transactions:** Create simulated payment records containing transaction IDs, amounts, and dates.
2. **Generate Bank Settlements:** Generate corresponding bank settlement records.
3. **Introduce Exceptions:** Simulate financial discrepancies to test reconciliation logic.
4. **Run Reconciliation:** Compare platform and bank records using transaction identifiers.
5. **Detect Exceptions:** Identify discrepancies and generate reconciliation results.
6. **Visualize Results:** Display transaction metrics, reconciliation summaries, and exception breakdowns.
7. **Export Reports:** Download reconciliation summaries and exception records as CSV files.

## 🔍 Exception Detection

The reconciliation engine is designed to identify the following exceptions:

| Exception Type | Description |
|---|---|
| Missing Settlement | A platform transaction has no corresponding bank settlement. |
| Late Settlement | A bank settlement is received later than expected. |
| Duplicate Entry | A transaction appears multiple times in bank settlement records. |
| Rounding Discrepancy | A difference exists between platform and settlement amounts. |
| Orphan Refund | A refund exists without a corresponding original transaction. |

## 📊 Application Modules

### 1. Dashboard
- Total transactions
- Matched transactions
- Mismatched transactions
- Reconciliation match rate
- Exception breakdown
- Transaction overview

### 2. Transactions
- View platform transactions
- View bank settlements
- Search transaction records
- Inspect transaction amounts and dates

### 3. Reconciliation
- Generate new transaction datasets
- Execute reconciliation
- View reconciliation summaries
- Inspect detected issues

### 4. Exceptions
- View detected exceptions
- Filter exceptions by type
- Analyze individual exception records

### 5. Reports
- Download reconciliation summary
- Export exception records
- Generate CSV reports

## 🧮 Reconciliation Metrics

**Match Rate**

```text
Match Rate = (Matched Transactions / Total Transactions) × 100
```

**Unmatched Transactions**

```text
Unmatched = Total Transactions - Matched Transactions
```

*Note: The unmatched calculation is a summary estimate. It should not be interpreted as a confirmed missing-settlement count unless the reconciliation engine explicitly classifies those records.*

## 🔮 Future Enhancements

- [ ] PostgreSQL database integration for persistent transaction storage.
- [ ] CSV and Excel file uploads for real-world reconciliation.
- [ ] Advanced transaction matching and amount validation.
- [ ] Manual exception investigation and resolution.
- [ ] Historical reconciliation reports.
- [ ] Automated scheduled reconciliation.
- [ ] User authentication and role-based access.
- [ ] Audit logs for financial operations.
- [ ] Bank API integration.

## 💡 Learning Outcomes

Through this project, I explored:

- Python application development.
- Financial transaction processing.
- Data manipulation using Pandas.
- Reconciliation algorithms and matching logic.
- Exception detection and handling.
- Interactive dashboard development using Streamlit.
- Data visualization using Plotly.
- Git and GitHub version control.

## 👨‍💻 Author

**Isha Padhal**

- GitHub: [@ishapadhal](https://github.com/ishapadhal)
- Project Repository: [reconciliation-system](https://github.com/ishapadhal/reconciliation-system)

---

⭐ If you find this project useful, consider giving the repository a star!

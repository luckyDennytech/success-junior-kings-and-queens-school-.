from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

file_path = r"C:\Users\DENNIS\Documents\HTML\Success kings and queens\school_data.xlsx"


@app.route('/')
def dashboard():
    df = pd.read_excel(file_path, sheet_name=0)  # or sheet_name="Sheet1"

    print("\n📊 Columns in your DataFrame:")
    print(df.columns)

    # convert numeric safely
    df["Total Expected Fees"] = pd.to_numeric(df["Total Expected Fees"], errors='coerce')
    df["Total Balance"] = pd.to_numeric(df["Total Balance"], errors='coerce')
    paid_cols = ["Paid ", "Paid", "Paid.1", "Paid.2"]
    for col in paid_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # calculations
    total_students = df[" Student index"].nunique()  # or .max() if using max index
    total_expected = df["Total Expected Fees"].sum()
    total_paid = df[paid_cols].sum().sum()
    total_balance = df["Total Balance"].sum()

    return render_template('admin_dashboard.htm',
                           total_students=total_students,
                           total_expected=total_expected,
                           total_paid=total_paid,
                           total_balance=total_balance)

if __name__ == '__main__':
    app.run(debug=True)

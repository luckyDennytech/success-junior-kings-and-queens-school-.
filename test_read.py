import pandas as pd

# Load the Excel file
file_path = r"C:\school_test\school_data.ods"
df = pd.read_excel(file_path, engine="odf")

# Drop empty student rows just in case
df = df.dropna(subset=["First Name"])

print("🎓 Welcome to Success Junior School Fee Checker")
print("Type 'exit' anytime to quit.\n")

while True:
    admission = input("Enter student index (e.g. 001): ").strip()

    if admission.lower() == "exit":
        print("👋 Thank you for using the fee checker. Goodbye!")
        break

    # Look up student by index
    student = df.loc[df["student index"] == admission]

    if not student.empty:
        row = student.iloc[0]
        print("\n✅ Student Details:")
        print(f"Name: {row['First Name']} {row['Last Name']}")
        print(f"Total Expected Fee: {row['Total Expected Fee']}")
        print(f"Total Paid: {row['Total Paid']}")
        print(f"Total Balance: {row['Total Balance']}\n")
    else:
        print("❌ Student not found. Please try again.\n")



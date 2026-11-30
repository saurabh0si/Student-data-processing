import numpy as np
import pandas as pd

PASS_MARK = 35
DEPARTMENTS = ("CS", "IT", "Mechanical")

students = [
    {"ID": 101, "Name": "Rahul", "Age": 20, "Marks": 85, "Department": "CS"},
    {"ID": 102, "Name": "Priya", "Age": 21, "Marks": 92, "Department": "IT"},
    {"ID": 103, "Name": "Aman", "Age": 19, "Marks": 76, "Department": "CS"},
    {"ID": 104, "Name": "Neha", "Age": 20, "Marks": 88, "Department": "IT"},
    {"ID": 105, "Name": "Rohan", "Age": 22, "Marks": 65, "Department": "CS"},
    {"ID": 106, "Name": "Simran", "Age": 21, "Marks": 95, "Department": "IT"},
    {"ID": 107, "Name": "Karan", "Age": 20, "Marks": 72, "Department": "CS"},
    {"ID": 108, "Name": "Anjali", "Age": 19, "Marks": 90, "Department": "IT"},
    {"ID": 109, "Name": "Vikas", "Age": 22, "Marks": 55, "Department": "CS"},
    {"ID": 110, "Name": "Pooja", "Age": 20, "Marks": 82, "Department": "IT"},
    {"ID": 111, "Name": "Ravi", "Age": 21, "Marks": 70, "Department": "Mechanical"},
]


def get_dataframe():
    return pd.DataFrame(students)


def display_students():
    print("\n--- STUDENT RECORDS ---")
    print(get_dataframe().to_string(index=False))


def numpy_analysis():
    print("\n--- NUMPY ANALYSIS ---")
    marks = np.array([s["Marks"] for s in students])
    print("Marks:", marks)
    print("Total Marks:", np.sum(marks))
    print("Average Marks:", round(np.mean(marks), 2))
    print("Highest Marks:", np.max(marks))
    print("Lowest Marks:", np.min(marks))
    print("Standard Deviation:", round(np.std(marks), 2))
    print("Students scoring above 80:", np.sum(marks > 80))


def pandas_analysis():
    print("\n--- PANDAS ANALYSIS ---")
    df = get_dataframe()
    print("\nMarks Series:")
    print(df["Marks"])
    print("\nComplete DataFrame:")
    print(df)


def filter_students():
    print("\n--- STUDENTS WITH MARKS ABOVE 80 ---")
    df = get_dataframe()
    print(df[df["Marks"] > 80].to_string(index=False))


def sort_students():
    print("\n--- SORTED STUDENT RECORDS ---")
    df = get_dataframe().sort_values(by="Marks", ascending=False)
    print(df.to_string(index=False))


def group_students():
    print("\n--- DEPARTMENT WISE ANALYSIS ---")
    df = get_dataframe()
    result = df.groupby("Department")["Marks"].agg(["count", "mean", "max", "min"])
    print(result.round(2))


def frequency_analysis():
    print("\n--- FREQUENCY ANALYSIS ---")
    df = get_dataframe()
    print("\nDepartment Frequency:")
    print(df["Department"].value_counts())
    print("\nAge Frequency:")
    print(df["Age"].value_counts())


def get_messy_data():
    df = get_dataframe()
    extra = pd.DataFrame([
        {"ID": 101, "Name": "Rahul", "Age": 20, "Marks": 85, "Department": "CS"},
        {"ID": 112, "Name": "Meena", "Age": 20, "Marks": np.nan, "Department": None},
        {"ID": 113, "Name": "Sameer", "Age": 21, "Marks": 150, "Department": "ECE"},
    ])
    return pd.concat([df, extra], ignore_index=True)


def data_cleaning():
    print("\n--- DATA CLEANING ---")
    df = get_messy_data()

    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    rows_before = len(df)
    df = df.drop_duplicates(subset="ID", keep="first")
    duplicates_removed = rows_before - len(df)

    df.loc[(df["Marks"] < 0) | (df["Marks"] > 100), "Marks"] = np.nan
    marks_filled = int(df["Marks"].isna().sum())
    df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
    df["Department"] = df["Department"].fillna("Unknown")

    print("\nRows before cleaning :", rows_before)
    print("Duplicates removed   :", duplicates_removed)
    print("Marks filled         :", marks_filled)
    print("Rows after cleaning  :", len(df))

    print("\nCleaned Data:")
    print(df.to_string(index=False))


def generate_report():
    print("\n========== STUDENT ANALYTICAL REPORT ==========")
    df = get_dataframe()

    print("\nTotal Students:", len(df))
    print("Average Marks:", round(df["Marks"].mean(), 2))
    print("Highest Marks:", df["Marks"].max())
    print("Lowest Marks:", df["Marks"].min())
    print("Valid Departments:", DEPARTMENTS)

    print("\nDepartment Wise Average Marks:")
    print(df.groupby("Department")["Marks"].mean().round(2))

    print("\nTop 3 Students:")
    print(df.nlargest(3, "Marks")[["Name", "Marks", "Department"]].to_string(index=False))

    passed = len(df[df["Marks"] >= PASS_MARK])
    failed = len(df[df["Marks"] < PASS_MARK])
    print(f"\nPass Students (Marks >= {PASS_MARK}):", passed)
    print(f"Fail Students (Marks < {PASS_MARK}):", failed)

    print("\n========== REPORT COMPLETED ==========")


def main():
    while True:
        print("\n======================================")
        print(" STUDENT DATA PROCESSING SYSTEM ")
        print("======================================")
        print("1. Display Student Records")
        print("2. NumPy Numerical Analysis")
        print("3. Pandas Series and DataFrame")
        print("4. Filter Students")
        print("5. Sort Students")
        print("6. Group Students")
        print("7. Frequency Analysis")
        print("8. Data Cleaning")
        print("9. Generate Analytical Report")
        print("10. Exit")

        try:
            choice = int(input("\nEnter Your Choice: "))
        except ValueError:
            print("Please Enter a Valid Number.")
            continue

        actions = {
            1: display_students,
            2: numpy_analysis,
            3: pandas_analysis,
            4: filter_students,
            5: sort_students,
            6: group_students,
            7: frequency_analysis,
            8: data_cleaning,
            9: generate_report,
        }

        if choice == 10:
            print("Thank You! Program Ended.")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid Choice! Try Again.")


if __name__ == "__main__":
    main()
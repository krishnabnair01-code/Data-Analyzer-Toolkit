import pandas as pd

def load_data(file_path):
    return pd.read_csv(file_path)

def analyze_data(df):
    summary = {}

    summary["rows"] = df.shape[0]
    summary["columns"] = df.shape[1]
    summary["statistics"] = df.describe()

    return summary

def display_summary(summary):
    print("Rows:", summary["rows"])
    print("Columns:", summary["columns"])
    print("\nStatistics:")
    print(summary["statistics"])

if __name__ == "__main__":
    df = load_data("data/sample_data.csv")
    summary = analyze_data(df)
    display_summary(summary)

import pandas as pd

def extract_data(file_path_here):

    print("Starting data extraction...")

    data = pd.read_csv(file_path)

    print("Data extracted successfully!")

    print(data.head(5))

    return data


if __name__ == "__main__":
    print("Data Engineering Pipeline Started!")

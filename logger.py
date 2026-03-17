import csv
import os

FILE_PATH = "data/traffic_log.csv"

def log_to_csv(df):
    file_exists = os.path.isfile(FILE_PATH)

    with open(FILE_PATH, mode='a', newline='') as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["src", "dst", "length", "anomaly"])

        for _, row in df.iterrows():
            writer.writerow([row['src'], row['dst'], row['len'], row['anomaly']])
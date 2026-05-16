import re
from pathlib import Path

import pandas as pd
import pdfplumber

PDF_PATH = r"C:\Users\sadia\Downloads\results.pdf"
OUT_PATH = "data/cleaned/final_dataset.csv"

CLASS_PREFIXES = [
    "VT2 Heck", "VT2 Fron", "BMW M240", "SP-PRO",
    "Cup 2", "Cup 3", "SP 10", "SP 9", "SP 8T", "SP 7",
    "SP 4T", "SP 3T", "SP 2T", "AT2", "AT3", "TCR", "V6", "V5"
]

MANUFACTURERS = [
    "Audi", "Porsche", "BMW", "Mercedes", "Aston Martin", "Lamborghini",
    "Ferrari", "Ford", "Toyota", "Hyundai", "Subaru", "VW", "Cupra",
    "McLaren", "Lynk", "Nissan"
]


def time_to_seconds(time_value):
    try:
        minutes, seconds = time_value.split(":")
        return int(minutes) * 60 + float(seconds)
    except Exception:
        return None


def get_class(details):
    for class_name in CLASS_PREFIXES:
        if class_name.lower() in details.lower():
            return class_name
    return "Unknown"


def get_manufacturer(details):
    for manufacturer in MANUFACTURERS:
        if manufacturer.lower() in details.lower():
            return manufacturer
    return "Unknown"


rows = []

with pdfplumber.open(PDF_PATH) as pdf:
    for page in pdf.pages:
        text = page.extract_text()

        if not text:
            continue

        for line in text.split("\n"):
            line = line.strip()

            match = re.search(
                r"^(\d+)\s+(\d+)\s+(.+?)\s+(\d+)\s+(\d{1,2}:\d{2}\.\d{3})\s+([\d.]+)\s*kph",
                line
            )

            if match:
                position, car_no, details, laps, best_time, avg_kph = match.groups()

                rows.append({
                    "Position": int(position),
                    "CarNo": car_no,
                    "Class": get_class(details),
                    "TeamCarDetails": details,
                    "Manufacturer": get_manufacturer(details),
                    "Laps": int(laps),
                    "BestTime": best_time,
                    "LapTimeSeconds": time_to_seconds(best_time),
                    "AverageKph": float(avg_kph)
                })


df = pd.DataFrame(rows)

Path("data/cleaned").mkdir(parents=True, exist_ok=True)

df.to_csv(OUT_PATH, index=False)

print(df.head())
print(f"Saved {len(df)} rows to {OUT_PATH}")

if len(df) == 0:
    print("\nNo rows extracted. Printing sample PDF text:\n")

    with pdfplumber.open(PDF_PATH) as pdf:
        sample_text = pdf.pages[0].extract_text()
        print(sample_text[:3000])
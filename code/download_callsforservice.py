# Script for downloading calls for service data from Berkeley PD
# This specific data set is stored in ArcGIS as a Feature Server.
import csv
import os
import time
import requests

SERVICE_URL = (
    "https://services7.arcgis.com/vIHhVXjE1ToSg0Fz/"
    "arcgis/rest/services/callsforservice_csv/FeatureServer/0/query"
)

OUTPUT_FILE = "data/calls_for_service.csv"

# Written so that we ask for 2,000 at a time, but the server may return only 1,000
BATCH_SIZE = 2000

MAX_RETRIES = 5


def get_batch(offset):
    params = {
        "where": "1=1",
        "outFields": "*",
        "returnGeometry": "false",
        "resultOffset": offset,
        "resultRecordCount": BATCH_SIZE,
        "f": "json",
    }

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(
                SERVICE_URL,
                params=params,
                timeout=60,
            )
            response.raise_for_status()

            data = response.json()

            if "error" in data:
                raise RuntimeError(data["error"])

            return data.get("features", [])

        except Exception as e:
            print(
                f"Request failed (attempt {attempt}/{MAX_RETRIES}): {e}"
            )

            if attempt == MAX_RETRIES:
                raise

            time.sleep(2 ** (attempt - 1))


def main():
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    print(f"Querying: {SERVICE_URL}")
    print(f"Downloading to: {OUTPUT_FILE}")
    print()

    offset = 0
    total_downloaded = 0
    first_batch = True

    print("Testing first request...")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
        writer = None

        while True:
            features = get_batch(offset)

            if not features:
                print()
                print("No more records returned.")
                break

            print(
                f"Received {len(features)} records "
                f"starting at offset {offset}."
            )

            rows = [feature["attributes"] for feature in features]

            if writer is None:
                fieldnames = list(rows[0].keys())
                writer = csv.DictWriter(
                    csvfile,
                    fieldnames=fieldnames,
                    extrasaction="ignore",
                )
                writer.writeheader()

            writer.writerows(rows)
            csvfile.flush()

            total_downloaded += len(rows)
            offset += len(rows)

            print(f"Total downloaded: {total_downloaded}")

            # The server may cap responses at 1,000 records.
            # We continue until it returns zero records.

    print()
    print("=" * 40)
    print("DOWNLOAD COMPLETE")
    print("=" * 40)
    print(f"Total records downloaded: {total_downloaded}")
    print(f"CSV file: {OUTPUT_FILE}")
    print("=" * 40)


if __name__ == "__main__":
    main()
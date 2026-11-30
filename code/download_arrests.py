# Script for downloading arrests data from Berkeley PD
# This specific data set is stored in ArcGIS, and this script
# parses through to download from Feature Server or CSV depending
# on the data type.
import csv
import json
import os
import time
import requests

ITEM_ID = "1c7ee9682ff84bf08bc833e43ab6286b"

OUTPUT_FILE = "data/arrests.csv"

BATCH_SIZE = 1000
MAX_RETRIES = 5

ARCGIS_ITEM_URL = (
    f"https://www.arcgis.com/sharing/rest/content/items/{ITEM_ID}"
)


def get_item_metadata():
    response = requests.get(
        ARCGIS_ITEM_URL,
        params={"f": "json"},
        timeout=60,
    )
    response.raise_for_status()

    data = response.json()

    if "error" in data:
        raise RuntimeError(data["error"])

    return data


def download_feature_service(service_url):
    """Download all records from an ArcGIS FeatureServer."""

    service_url = service_url.rstrip("/")

    if service_url.endswith("/FeatureServer"):
        query_url = service_url + "/0/query"
    elif service_url.endswith("/FeatureServer/0"):
        query_url = service_url + "/query"
    else:
        query_url = service_url + "/query"

    print(f"Query URL: {query_url}")
    print()

    offset = 0
    total = 0
    writer = None

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8",
    ) as csvfile:

        while True:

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
                        query_url,
                        params=params,
                        timeout=120,
                    )
                    response.raise_for_status()

                    data = response.json()

                    if "error" in data:
                        raise RuntimeError(data["error"])

                    break

                except Exception as e:

                    print(
                        f"Request failed "
                        f"(attempt {attempt}/{MAX_RETRIES}): {e}"
                    )

                    if attempt == MAX_RETRIES:
                        raise

                    time.sleep(2 ** (attempt - 1))

            features = data.get("features", [])

            if not features:
                break

            rows = [
                feature.get("attributes", {})
                for feature in features
            ]

            if writer is None:

                writer = csv.DictWriter(
                    csvfile,
                    fieldnames=list(rows[0].keys()),
                    extrasaction="ignore",
                )

                writer.writeheader()

            writer.writerows(rows)
            csvfile.flush()

            total += len(rows)
            offset += len(rows)

            print(
                f"Downloaded {len(rows):,} records "
                f"(total: {total:,})"
            )

    return total


def download_csv_item():
    """
    Download an ArcGIS CSV item.

    ArcGIS CSV items expose their data through the item
    data endpoint. If the response contains a URL, follow it.
    """

    data_url = ARCGIS_ITEM_URL + "/data"

    response = requests.get(
        data_url,
        params={"f": "json"},
        timeout=120,
    )
    response.raise_for_status()

    content_type = response.headers.get(
        "Content-Type",
        "",
    ).lower()

    if "text/csv" in content_type:
        with open(OUTPUT_FILE, "wb") as f:
            f.write(response.content)

        return True

    try:
        data = response.json()
    except ValueError:
        data = None

    if data is None:
        with open(OUTPUT_FILE, "wb") as f:
            f.write(response.content)

        return True

    urls = []

    def find_urls(value):

        if isinstance(value, dict):

            for v in value.values():
                find_urls(v)

        elif isinstance(value, list):

            for v in value:
                find_urls(v)

        elif isinstance(value, str):

            if value.startswith("http"):
                urls.append(value)

    find_urls(data)

    candidates = [
        url for url in urls
        if (
            ".csv" in url.lower()
            or "download" in url.lower()
            or "export" in url.lower()
        )
    ]

    if not candidates:
        debug_file = "data/arrests_arcgis_response.json"

        with open(
            debug_file,
            "w",
            encoding="utf-8",
        ) as f:
            json.dump(data, f, indent=2)

        raise RuntimeError(
            "Could not find the CSV download URL. "
            f"Raw ArcGIS response saved to {debug_file}"
        )

    download_url = candidates[0]

    print(f"CSV download URL: {download_url}")
    print()

    csv_response = requests.get(
        download_url,
        timeout=120,
    )
    csv_response.raise_for_status()

    with open(OUTPUT_FILE, "wb") as f:
        f.write(csv_response.content)

    return True


def main():

    os.makedirs("data", exist_ok=True)

    print("Resolving Berkeley PD dataset...")
    print(f"Dataset ID: {ITEM_ID}")
    print()

    metadata = get_item_metadata()

    print(
        f"Dataset: {metadata.get('title', 'Unknown')}"
    )
    print(
        f"Type: {metadata.get('type', 'Unknown')}"
    )
    print(
        f"Owner: {metadata.get('owner', 'Unknown')}"
    )
    print()

    item_type = metadata.get("type")
    service_url = metadata.get("url")

    if item_type in (
        "Feature Service",
        "Feature Service Layer",
    ):

        if not service_url:
            raise RuntimeError(
                "ArcGIS reports a Feature Service, "
                "but no service URL was provided."
            )

        print("Detected Feature Service.")
        print(f"Service URL: {service_url}")
        print()

        total = download_feature_service(service_url)

        print()
        print("=" * 50)
        print("DOWNLOAD COMPLETE")
        print("=" * 50)
        print(f"Total records: {total:,}")
        print(f"CSV file: {OUTPUT_FILE}")
        print("=" * 50)

        return

    if item_type == "CSV":

        print("Detected CSV dataset.")
        print("Downloading CSV...")
        print()

        download_csv_item()

        print()
        print("=" * 50)
        print("DOWNLOAD COMPLETE")
        print("=" * 50)
        print(f"CSV file: {OUTPUT_FILE}")
        print("=" * 50)

        return

    raise RuntimeError(
        f"Unsupported ArcGIS item type: {item_type!r}\n"
        f"Service URL: {service_url!r}"
    )


if __name__ == "__main__":
    main()
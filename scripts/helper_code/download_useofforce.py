# Script for downloading use of force data from Berkeley PD
# This specific data set is stored in ArcGIS.

# ArcGIS returns JSON describing the item's data and then 
# looks for a downloadable CSV file.
import os
import requests

ITEM_ID = "589c81d7e33f49748525c9c9df751ab7"

OUTPUT_FILE = "data/use_of_force.csv"

ITEM_URL = (
    f"https://www.arcgis.com/sharing/rest/content/items/"
    f"{ITEM_ID}"
)

DOWNLOAD_URL = (
    f"https://www.arcgis.com/sharing/rest/content/items/"
    f"{ITEM_ID}/data"
)


def main():
    os.makedirs("data", exist_ok=True)

    print("Getting ArcGIS item information...")
    print(f"Item ID: {ITEM_ID}")
    print()

    response = requests.get(
        ITEM_URL,
        params={"f": "json"},
        timeout=60,
    )
    response.raise_for_status()

    metadata = response.json()

    if "error" in metadata:
        raise RuntimeError(metadata["error"])

    print(f"Dataset: {metadata.get('title')}")
    print(f"Type: {metadata.get('type')}")
    print(f"Owner: {metadata.get('owner')}")
    print(f"Created: {metadata.get('created')}")
    print(f"Modified: {metadata.get('modified')}")
    print()

    if metadata.get("type") != "CSV":
        raise RuntimeError(
            f"Expected a CSV item, but ArcGIS reports "
            f"type={metadata.get('type')!r}"
        )

    # ArcGIS CSV items can expose the actual file through the item's data/download mechanism.
    print("Downloading CSV...")
    print(f"URL: {DOWNLOAD_URL}")
    print()

    response = requests.get(
        DOWNLOAD_URL,
        params={"f": "json"},
        timeout=120,
    )

    response.raise_for_status()

    print(f"HTTP status: {response.status_code}")
    print(
        f"Content-Type: "
        f"{response.headers.get('Content-Type')}"
    )


    try:
        data = response.json()
    except ValueError:
        data = None

    if isinstance(data, dict):

        def find_urls(value):
            urls = []

            if isinstance(value, dict):
                for v in value.values():
                    urls.extend(find_urls(v))

            elif isinstance(value, list):
                for v in value:
                    urls.extend(find_urls(v))

            elif isinstance(value, str):
                if value.startswith("http"):
                    urls.append(value)

            return urls

        urls = find_urls(data)

        print()
        print("URLs found in ArcGIS response:")

        for url in urls:
            print(f"  {url}")

        csv_urls = [
            url for url in urls
            if ".csv" in url.lower()
            or "download" in url.lower()
            or "export" in url.lower()
        ]

        if not csv_urls:
            debug_file = (
                "data/use_of_force_arcgis_response.json"
            )

            import json

            with open(
                debug_file,
                "w",
                encoding="utf-8",
            ) as f:
                json.dump(data, f, indent=2)

            raise RuntimeError(
                "ArcGIS returned JSON metadata but no CSV "
                "download URL was found.\n"
                f"Raw response saved to: {debug_file}"
            )

        download_url = csv_urls[0]

        print()
        print(f"Downloading from: {download_url}")

        csv_response = requests.get(
            download_url,
            timeout=120,
        )
        csv_response.raise_for_status()

        with open(
            OUTPUT_FILE,
            "wb",
        ) as f:
            f.write(csv_response.content)

    else:
        with open(
            OUTPUT_FILE,
            "wb",
        ) as f:
            f.write(response.content)

    print()
    print("=" * 50)
    print("DOWNLOAD COMPLETE")
    print("=" * 50)
    print(f"CSV file: {OUTPUT_FILE}")
    print("=" * 50)


if __name__ == "__main__":
    main()
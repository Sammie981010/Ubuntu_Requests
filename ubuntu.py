import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    print("🌍 Ubuntu: I am because we are — let's fetch and share an image together!")

    # Prompt user for URL
    url = input("Please enter the URL of the image you’d like to fetch: ").strip()

    # Create directory if it doesn’t exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch the image
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise error for bad status codes

        # Extract filename from URL, or generate one if missing
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL has no file name
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)

        print(f"✅ Image successfully fetched and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Error: Invalid URL. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Connection Error: Unable to reach the server.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()

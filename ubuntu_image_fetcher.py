import os
import requests
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    """
    Fetches an image from the provided URL and saves it into the Fetched_Images directory.
    """

    # Create directory if it does not exist (Ubuntu principle: sharing/organization)
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Respectful connection with headers
        headers = {
            "User-Agent": "UbuntuImageFetcher/1.0 (Respecting Community)"
        }

        response = requests.get(url, headers=headers, timeout=10)

        # Check for HTTP errors
        response.raise_for_status()

        # Validate content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"⚠️ The URL does not point to an image: {url}")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  
            # If no filename in URL, generate a hash-based name
            filename = hashlib.md5(url.encode()).hexdigest() + ".jpg"

        save_path = os.path.join(save_dir, filename)

        # Prevent duplicate downloads
        if os.path.exists(save_path):
            print(f"ℹ️ Skipping duplicate: {filename}")
            return

        # Save the image in binary mode
        with open(save_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved as {save_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Try again later.")
    except Exception as err:
        print(f"❌ An error occurred: {err}")

def main():
    print("🌍 Ubuntu Image Fetcher: 'I am because we are'")
    urls = input("Enter image URL(s), separated by spaces:\n> ").split()

    for url in urls:
        fetch_image(url)

if __name__ == "__main__":
    main()

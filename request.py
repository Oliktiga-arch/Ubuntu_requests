import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Prompt the user for a URL
    url = input("https://images.pexels.com/photos/1906658/pexels-photo-1906658.jpeg: ").strip()

    # Create directory for storing images
    save_dir = "d:/database"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Try to fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for HTTP issues

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If URL does not contain a filename
            filename = "downloaded_image.jpg"

        save_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(save_path, "wb") as file:
            file.write(response.content)

        print(f"✅ Image saved successfully as: {save_path}")

    except requests.exceptions.MissingSchema:
        print("⚠️ Invalid URL format. Please include 'http://' or 'https://'.")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP error occurred: {e}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("⚠️ The request timed out. Try again later.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()

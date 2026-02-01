import requests

def web_scraper():
    # 1. Ask the user for the URL
    url = input("Enter the URL to scrape (include http:// or https://): ")

    try:
        # 2. Set a User-Agent so the request looks like it's coming from a browser
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        print(f"[*] Fetching content from {url}...")
        response = requests.get(url, headers=headers, timeout=10)

        # Check if the request was successful
        response.raise_for_status()

        # 3. Save the content to scraped.txt
        with open("scraped.txt", "w", encoding="utf-8") as file:
            file.write(response.text)
        
        print("[+] Success! Content saved to scraped.txt")

    except requests.exceptions.HTTPError as errh:
        print(f"[-] HTTP Error: {errh}")
    except requests.exceptions.ConnectionError:
        print("[-] Error: Could not connect. Check the URL or your internet.")
    except Exception as e:
        print(f"[-] An unexpected error occurred: {e}")

if __name__ == "__main__":
    web_scraper()

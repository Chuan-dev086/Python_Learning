import requests

# the url we want to get
url = "https://api.bilibili.com/x/web-interface/popular?ps=5"

# pretend as browser
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

print("Requesting Bilibili trending videos...")


try:
    # Sending request
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    # Parse JSON data
    data = response.json()

    # Bilibili returns a dictionary containing a 'data' key, which includes a 'list' of videos
    video_list = data["data"]["list"]

    print("\n🎉 Request successful! Top 5 Trending Bilibili Videos:")

    # Iterate through the top 5 videos
    for index, video in enumerate(video_list):
        title = video["title"]
        author = video["owner"]["name"]
        print(f"{index + 1}. {title} (Uploader: {author})")

except requests.exceptions.RequestException as e:
    print("\nNetwork error occurred:")
    print(f"Error details: {e}")


except KeyError as e:
    # Executed if the expected keys are missing from the response format
    print(f"\nData format parsing failed, missing key: {e}")

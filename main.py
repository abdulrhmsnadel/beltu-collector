import json
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def create_session():
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session = requests.Session()
    session.mount("https://", adapter)
    session.headers.update({"User-Agent": "Beltu-Collector/1.0"})
    return session


def fetch_profile(session, username):
    url = f"https://api.github.com/users/{username}"
    try:
        r = session.get(url, timeout=(3.05, 5))
        r.raise_for_status()
        data = r.json()
        profile = {
            "name": data.get("name"),
            "repos": data.get("public_repos"),
            "followers": data.get("followers"),
            "avatar_url": data.get("avatar_url"),
        }
        return profile
    except requests.exceptions.RequestException as e:
        print("Failed to fetch profile:", e)
        return None


def download_avatar(session, url, filename):
    try:
        with session.get(url, stream=True, timeout=(3.05, 10)) as r:
            r.raise_for_status()
            with open(filename, "wb") as file_handle:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        file_handle.write(chunk)
        print("Avatar saved:", filename)
    except requests.exceptions.RequestException as e:
        print("Failed to download avatar:", e)


# تشغيل المشروع
username = input("Enter GitHub username: ").strip()

if not username:
    print("Username cannot be empty.")
else:
    with create_session() as s:
        info = fetch_profile(s, username)

        if info:
            print("Profile:", info)

            json_filename = f"{username}_profile.json"
            with open(json_filename, "w", encoding="utf-8") as f:
                json.dump(info, f, indent=4, ensure_ascii=False)
            print("Profile saved:", json_filename)

            if info["avatar_url"]:
                download_avatar(s, info["avatar_url"], f"{username}_avatar.png")

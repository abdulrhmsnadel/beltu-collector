# Beltu Collector

A lightweight Python CLI script that fetches a GitHub user's public profile information via the GitHub REST API, exports it as formatted JSON, and downloads the user's avatar image.

## Features

- **Resilient HTTP Session**: Uses `requests.Session` with automatic retries (`total=3`, `backoff_factor=1`) on transient status codes (`429`, `500`, `502`, `503`, `504`) and a custom `Beltu-Collector/1.0` `User-Agent` header.
- **Explicit Timeouts & Error Handling**: Enforces connect/read timeouts (`(3.05, 5)` for profile requests and `(3.05, 10)` for avatar downloads) and handles `requests.exceptions.RequestException` gracefully.
- **JSON Export**: Saves the collected profile fields (`name`, `repos`, `followers`, `avatar_url`) to `<username>_profile.json` with UTF-8 encoding and readable indentation.
- **Streamed Avatar Download**: Downloads the profile avatar in `8192`-byte chunks (`stream=True`) and saves it as `<username>_avatar.png`.

## Project Structure

- `main.py` — Core script containing:
  - `create_session()`: Configures and returns a `requests.Session` with `HTTPAdapter`, `Retry`, and the `User-Agent` header.
  - `fetch_profile(session, username)`: Queries `https://api.github.com/users/{username}` and extracts `name`, `public_repos` (as `repos`), `followers`, and `avatar_url`.
  - `download_avatar(session, url, filename)`: Streams and writes the avatar image file locally.
- `requirements.txt` — Python dependencies (`requests`).
- `.gitignore` — Excludes virtual environments, Python cache files, and generated `*_profile.json` / `*_avatar.png` outputs.

## Requirements

- Python 3.x
- `requests` (includes `urllib3`)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the script and enter a GitHub username when prompted:

```bash
python main.py
```

Example:

```text
Enter GitHub username: octocat
Profile: {'name': 'The Octocat', 'repos': 8, 'followers': ..., 'avatar_url': 'https://avatars.githubusercontent.com/u/583231?v=4'}
Profile saved: octocat_profile.json
Avatar saved: octocat_avatar.png
```

### Generated Output

- `<username>_profile.json`:
  ```json
  {
      "name": "The Octocat",
      "repos": 8,
      "followers": 1000,
      "avatar_url": "https://avatars.githubusercontent.com/u/583231?v=4"
  }
  ```
- `<username>_avatar.png`: The user's GitHub profile image.

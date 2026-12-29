# Beltu Collector

A simple Python script that gets a GitHub user's profile info, saves it to a JSON file, and downloads their avatar.

## What it does

- Asks for a GitHub username.
- Fetches their name, public repos count, followers count, and avatar URL from the GitHub API.
- Saves the data to `<username>_profile.json`.
- Downloads the avatar image as `<username>_avatar.png`.

## How to run

Install `requests`:

```bash
pip install -r requirements.txt
```

Run the script:

```bash
python main.py
```

Then enter a GitHub username when asked.

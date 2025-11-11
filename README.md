# Instagram Giveaway Comment Scraper & Random Winner Picker

This tool automates the process of collecting comments from an Instagram post and randomly picking giveaway winners fairly. It logs into Instagram, loads **all comments** (including when Instagram hides part of the list behind "Load more comments"), extracts usernames + comment text, and lets you randomly draw winners live in your terminal.

This script is useful for:
- Giveaways
- Raffles
- Audience engagement events
- Brand collaborations / influencer campaigns

---

## ✨ Features

- Automated Instagram login (supports manual 2FA)
- Loads **all** comments, no matter how many (scroll + load-more)
- Extracts:
  - **Username**
  - **Full comment text** (including emojis and @mentions)
- Prevents duplicate winners in a single draw
- Allows **re-drawing winners without restarting** the script
- Uses `.env` to securely store your Instagram credentials

---

## 🛠️ Requirements

### Software
- Python 3.8+
- Google Chrome
- Matching ChromeDriver

### Python Dependencies
Install with:

```bash
pip install selenium python-dotenv
```
---

## 🔐 Setup Environment Variables
```ini
IG_USERNAME=your_instagram_username
IG_PASSWORD=your_instagram_password
```
⚠️ Make sure `.env` is listed in .gitignore so your password is never pushed to GitHub.

---

## ▶️ Usage
Run the script from terminal (PowerShell, Bash, or CMD):
```bash
python main.py --url "https://www.instagram.com/POST_URL_HERE/" --winners 2
```
Example:
```bash
python main.py --url "https://www.instagram.com/reel/DQnkhJ-kUPj/" --winners 3
```

---

## Interactive Controls During Winner Drawing
| Action | Command |
|------------|-------------|
| Draw again | Press Enter |
| Quit program | Type `q` and press Enter |

🎉 What Happens When You Run It
1. Chrome opens and logs into Instagram
2. You complete 2FA manually if required
3. Script loads all comments by scrolling + clicking load-more
4. Comments are extracted: @username + comment text
5. Winners are randomly selected and displayed like this:
```ruby
🎉 Picking winners...

Drawing winner #1...
🏆 Winner #1: @username123 — “Tagged my friends 🤍🔥”

Drawing winner #2...
🏆 Winner #2: @anotherperson — “This looks amazing!!”

🎊 Final Winners 🎊
1. @username123 — Tagged my friends 🤍🔥
2. @anotherperson — This looks amazing!!
```

---

## 📁 Project Structure
```bash
project/
│ main.py
│ .env
│ .gitignore
│ README.md
```

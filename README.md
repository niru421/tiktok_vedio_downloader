# TikTok downloader — README (with credit)

> **TikTok downloader**  
> Small project to download TikTok videos while preserving watermarks and asking for confirmation that you have the rights to download and use the video.  
>
> **Important:** I cannot help with removing watermarks or any other step that strips attribution or bypasses platform protections.

---

## Project author & credit
**Author:** Nirob Shaha  
**Copyright / Attribution:** © 2025 *Nirob Shaha*. All content produced from or distributed with this project **must** include the copyright attribution `Nirob Shaha`. When you publish, share, or reuse materials from this project (README, screenshots, derived code, exported files, etc.), include that attribution visibly.

---

## What is included
- `downloader.py` — small CLI wrapper around `yt-dlp` that prompts for a permission confirmation.
- `requirements.txt` — dependencies for the project.
- `app.py` — (optional) small web UI wrapper that returns the downloaded file to the browser.  
(Adjust filenames/paths to match your repository structure.)

---

## Setup
1. Create a Python 3.8+ virtual environment (recommended).

PowerShell example:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r "C:\Users\NIRU\Desktop\Tiktok vedio downloader\requirements.txt"
```

---

## Usage — CLI
Interactive confirmation:
```powershell
python "C:\Users\NIRU\Desktop\Tiktok vedio downloader\downloader.py" "https://www.tiktok.com/@username/video/123..."
```

Automatically agree to the legal notice (only use this if you **actually** have rights):
```powershell
python "C:\Users\NIRU\Desktop\Tiktok vedio downloader\downloader.py" "https://www.tiktok.com/@username/video/123..." --agree
```

**Note:** The script prompts for confirmation that you have the rights to download/use the video and preserves watermarks.

---

## Web UI
1. Install requirements (see Setup above).
2. Run the web app locally:
```powershell
cd "C:\Users\NIRU\Desktop\Tiktok vedio downloader"
python app.py
# then open http://127.0.0.1:5000 in your browser
```

### Notes about the Web UI
- The web UI uses `yt-dlp` to download the video and returns the file to your browser.
- Watermarks are preserved and the web form includes a legal notice that users must confirm before downloading.
- Intended for **local/personal use only**. Deploying a public service requires you to check terms of service, billing/tax, and copyright laws.

---

## How it works
- This script uses `yt-dlp` (Python API) and understands various TikTok URL formats.
- Downloads the video as delivered by TikTok (watermark preserved).
- If a video is private, region-blocked, or otherwise protected, the download may fail.

---

## Integrating into another application
If you want to embed this functionality in another application, prefer using `yt-dlp`'s programmatic API directly. The `downloader.py` already demonstrates a minimal Python API usage pattern that can be adapted.

---

## Troubleshooting
- **Import errors** — ensure your virtual environment is active and that `yt-dlp` is installed.
- **Downloads fail for specific videos** — open the URL in a browser to confirm the video is publicly available.
- **Private/protected videos** — cannot be downloaded by `yt-dlp` if access is restricted.

---

## Legal & ethical
- **Only download content you have permission to use.** Do **not** remove watermarks or attribution — that may violate creators' rights and TikTok's terms of service.
- This project intentionally *preserves watermarks* and requires an explicit confirmation that you have rights to the content.
- Deploying this as a public service may require legal review, compliance checks, and appropriate policies (copyright, privacy, billing, taxes).
- **I will not assist** with removing watermarks, bypassing DRM, or otherwise stripping attribution or platform protections.

---

## License & attribution requirement
This repository is provided for educational and permitted personal use. By using or distributing materials derived from this project you agree to include the following attribution where visible:

```
© 2025 Nirob Shaha — Used with permission.
```

Place that text in README, documentation, or other appropriate places when you publish, distribute, or otherwise share outputs produced with this project. If you adapt code or documentation for another public project, include the same credit.

---

## Contact / author
**Nirob Shaha**

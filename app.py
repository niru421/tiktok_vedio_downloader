import os
import shutil
import tempfile
import uuid
from pathlib import Path

from flask import Flask, request, render_template, send_file, flash, redirect, url_for
from yt_dlp import YoutubeDL
from werkzeug.utils import secure_filename


app = Flask(__name__)
app.secret_key = os.urandom(24)

DOWNLOAD_DIR = Path(tempfile.gettempdir()) / "tiktok_downloader_files"
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

YDL_BASE_OPTS = {
    'format': 'bestvideo+bestaudio/best',
    'merge_output_format': 'mp4',
    'noplaylist': True,
    # keep yt-dlp from being completely silent so we can capture useful error messages
    'quiet': False,
    'no_warnings': True,
}


class YTDLPLogger:
    def debug(self, msg):
        # yt-dlp sends a lot of debug; map to debug
        app.logger.debug(msg)

    def info(self, msg):
        app.logger.info(msg)

    def warning(self, msg):
        app.logger.warning(msg)

    def error(self, msg):
        app.logger.error(msg)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/download', methods=['POST'])
def download():
    url = request.form.get('url', '').strip()
    if not url:
        flash('Please provide a TikTok URL.')
        return redirect(url_for('index'))

    # (Agreement checkbox removed) proceed if URL provided

    token = uuid.uuid4().hex
    safe_token = secure_filename(token)
    outtmpl = str(DOWNLOAD_DIR / (safe_token + '.%(ext)s'))

    ydl_opts = dict(YDL_BASE_OPTS)
    ydl_opts['outtmpl'] = outtmpl

    try:
        # attach our logger so errors are forwarded to Flask logs
        ydl_opts['logger'] = YTDLPLogger()
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)

        # Determine saved file path
        ext = info.get('ext') or 'mp4'
        saved = DOWNLOAD_DIR / f"{safe_token}.{ext}"
        if not saved.exists():
            # Try to locate any file starting with the token (fallback)
            matches = list(DOWNLOAD_DIR.glob(f"{safe_token}.*"))
            if matches:
                saved = matches[0]
            else:
                msg = 'Download finished but output file could not be located.'
                app.logger.error(msg)
                return (msg, 500)

        # Provide the file for download with the original title as filename when possible
        title = info.get('title') or 'tiktok_video'
        download_name = secure_filename(f"{title}.{saved.suffix.lstrip('.')}")

        return send_file(
            str(saved),
            as_attachment=True,
            download_name=download_name,
        )

    except Exception as e:
        # Log the full exception and return error text so the client JS can show it
        app.logger.exception('Download failed')
        return (f'Download failed: {e}', 500)
    finally:
        # Best-effort cleanup: remove files older than a day from the temp dir
        try:
            for f in DOWNLOAD_DIR.iterdir():
                try:
                    if f.is_file() and (f.stat().st_mtime < (os.time() - 24 * 3600)):
                        f.unlink()
                except Exception:
                    pass
        except Exception:
            pass


if __name__ == '__main__':
    # For local development only. Use a production WSGI server for deployment.
    app.run(host='0.0.0.0', port=5000, debug=True)

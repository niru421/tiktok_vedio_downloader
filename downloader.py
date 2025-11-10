#!/usr/bin/env python3
"""
Simple TikTok downloader wrapper using yt-dlp. This script WILL preserve watermarks and
will ask for confirmation that you have the right to download and use the video.

Do NOT use this script to remove watermarks or to infringe copyright.
"""
import argparse
import sys
from pathlib import Path

try:
    from yt_dlp import YoutubeDL
except Exception as e:
    print("yt-dlp is required. Install with: pip install -r requirements.txt")
    raise


def download_tiktok(url: str, outtmpl: str):
    opts = {
        'outtmpl': outtmpl,
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'quiet': False,
        'no_warnings': True,
    }
    with YoutubeDL(opts) as ydl:
        ydl.download([url])


def confirm_agreement(force: bool) -> bool:
    if force:
        return True
    print("\nLegal & usage notice:")
    print(" - Only download videos you own or have explicit permission to use.")
    print(" - Do NOT remove watermarks or otherwise remove attribution unless you have permission.")
    ans = input('\nI confirm I have the right to download and use this video (y/N): ').strip().lower()
    return ans == 'y' or ans == 'yes'


def main():
    p = argparse.ArgumentParser(description='Download a TikTok video (preserves watermark).')
    p.add_argument('url', help='TikTok video URL')
    p.add_argument('-o', '--output', default='%(title)s.%(ext)s', help='Output filename template (yt-dlp style)')
    p.add_argument('--agree', action='store_true', help='Automatically agree to the legal notice')
    args = p.parse_args()

    if not confirm_agreement(args.agree):
        print('Consent not given; aborting.')
        sys.exit(1)

    out_dir = Path('.').resolve()
    print(f"Saving into: {out_dir}\n")

    try:
        download_tiktok(args.url, args.output)
        print('\nDownload finished.')
    except Exception as e:
        print('\nDownload failed: ', e)
        sys.exit(2)


if __name__ == '__main__':
    main()

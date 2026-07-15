# YouTube Downloader

Minimal Python script using the **yt-dlp** library for downloading YouTube videos, playlists, shorts and livestreams with the highest video + audio quality possible, including chapters, metadata (title, channel/uploader, upload date, description, original URL, ...), subtitles and thumbnails, all in a single MKV file!

This code was written to avoid user verification via cookies. The script has no limit for amount of downloads and continues to download after a short connection outage.

To display MKV details i personally use **mediainfo**.

<br><br>

## Dependencies

**Install system dependencies:**

`sudo apt update && sudo apt install -y ffmpeg pipx`

<br>

**Install yt-dlp via pipx:**

`pipx install yt-dlp && yt-dlp --version && pipx ensurepath`

<br><br>

## Usage

**Download one video:**

`py script.py <URL>`

<br>

**Download multiple videos or playlists:**

`py script.py <file>`

Format of `<file>`: one video URL per line.

<br>

**If download doesn't start, try reinstalling yt-dlp library:**

`pipx uninstall yt-dlp && pipx install yt-dlp && pipx ensurepath`

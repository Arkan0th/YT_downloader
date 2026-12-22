# YouTube Downloader

Minimal Python script using the [**yt-dlp**](https://github.com/yt-dlp/yt-dlp) library for downloading any YouTube media with no limitations of media length or size. Media is downloaded in best audio/video quality possible, chapters, subtitles, thumbnails and all metadata are included as well, everything in single MKV file.

<ins>**This script bypasses JavaScript and cookie verifiaction!**</ins>

To display MKV file details one can use [**mediainfo**](https://mediaarea.net/en/MediaInfo).

<br>

## Installation

```bash
sudo apt update && sudo apt install -y ffmpeg pipx
pipx install "yt-dlp[default]"
pipx ensurepath
```

<br>

## Usage

Download individual media or use a text file containing one URL per line:

```bash
python3 script.py <URL>
python3 script.py <file>
```

<br>

## Known issues

Anti-bot measures and [**yt-dlp**](https://github.com/yt-dlp/yt-dlp) workarounds is never-ending struggle, if the script gets flagged as bot, reinstall the [**yt-dlp**](https://github.com/yt-dlp/yt-dlp) library:

```bash
pipx uninstall yt-dlp
pipx install "yt-dlp[default]"
```

If the script gets flagged anyway, try temporary changing VPN servers or disabling it completely for the download. VPN support problems are caused by patched [**yt-dlp**](https://github.com/yt-dlp/yt-dlp) workarounds by YouTube.

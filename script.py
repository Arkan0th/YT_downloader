import subprocess
import sys
import pathlib

DOWNLOAD_DIR = pathlib.Path(__file__).parent.resolve()

def download(target):
    cmd = [
        "yt-dlp",

        "--live-from-start",
        "--wait-for-video", "300",

        "--retries", "infinite",
        "--fragment-retries", "infinite",

        "--yes-playlist",

        "-f", "bestvideo+bestaudio/best",
        "--merge-output-format", "mkv",

        "--add-metadata",
        "--convert-thumbnails", "jpg",
        "--embed-thumbnail",
        "--embed-chapters",

        # Force output directly into this folder
        "-P", str(DOWNLOAD_DIR),

        # IMPORTANT: no slashes → no directories created
        "-o", "%(playlist_index|)03d%(playlist_index& - |)s%(title).120B.%(ext)s",

        target
    ]

    result = subprocess.run(cmd)

    if result.returncode == 0:
        print("Download completed successfully.")
    else:
        print(f"Download completed with warnings/errors (exit code {result.returncode})")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 yt.py <URL | file.txt>")
        sys.exit(1)

    arg = sys.argv[1]

    if pathlib.Path(arg).is_file():
        arg = f"--batch-file={arg}"

    download(arg)


if __name__ == "__main__":
    main()

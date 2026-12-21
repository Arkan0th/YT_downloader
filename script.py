#!/usr/bin/env python3
import argparse
import pathlib
import shutil
import subprocess
import sys

DOWNLOAD_DIR = pathlib.Path(__file__).parent.resolve()

def build_command(target, *, wait_live=False, dry_run=False):
    cmd = [
        "yt-dlp",

        "--ignore-config",
        "--no-cookies",
        "--no-cookies-from-browser",

        "--continue",
        "--part",
        "--no-abort-on-error",
        "--retries", "10",
        "--fragment-retries", "10",
        "--retry-sleep", "http:exp=10",
        "--retry-sleep", "fragment:exp=10",
        "--abort-on-unavailable-fragments",

        "--sleep-requests", "1",
        "--sleep-interval", "2",
        "--max-sleep-interval", "2",

        "--yes-playlist",
        "--live-from-start",

        "-f", "bestvideo+bestaudio/best",
        "--merge-output-format", "mkv",
        "--remux-video", "mkv",

        "--add-metadata",
        "--convert-thumbnails", "webp>png",
        "--embed-thumbnail",
        "--embed-chapters",

        "-P", str(DOWNLOAD_DIR),
        "-o", "%(playlist_index|)03d%(playlist_index& - |)s%(title).120B.%(ext)s",
    ]

    if wait_live:
        cmd.extend(["--wait-for-video", "60"])
    else:
        cmd.append("--no-wait-for-video")

    if dry_run:
        cmd.append("--simulate")

    if target.startswith(("https://", "http://")):
        cmd.extend(["--", target])
    else:
        cmd.extend(["--batch-file", str(pathlib.Path(target).expanduser().resolve())])

    return cmd


def main():
    parser = argparse.ArgumentParser(
        description="Download any YouTube media!"
    )
    parser.add_argument("target", help="Video/playlist URL or a text file of URLs")
    parser.add_argument(
        "--wait-live", action="store_true",
        help="Wait for a scheduled livestream; retry every 60s indefinitely"
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Test extraction and format selection without downloading media"
    )
    args = parser.parse_args()
    target = args.target.strip()

    if not target.startswith(("https://", "http://")):
        try:
            valid_file = pathlib.Path(target).expanduser().is_file()
        except OSError:
            valid_file = False
        if not valid_file:
            parser.error("Provide an HTTP(S) URL or an existing file of URLs.")

    required = ["yt-dlp"] if args.dry_run else ["yt-dlp", "ffmpeg", "ffprobe"]
    missing = [program for program in required if shutil.which(program) is None]
    if missing:
        print("Not found on PATH: " + ", ".join(missing), file=sys.stderr)
        return 127

    cmd = build_command(
        target,
        wait_live=args.wait_live,
        dry_run=args.dry_run,
    )

    try:
        result = subprocess.run(cmd, check=False)
    except KeyboardInterrupt:
        print("\nInterrupted. Rerun the same command to resume remaining downloads.",
              file=sys.stderr)
        return 130
    except OSError as exc:
        print(f"Could not launch yt-dlp: {exc}", file=sys.stderr)
        return 1

    if result.returncode == 0:
        print("Finished successfully.")
    else:
        print(f"Finished with errors (exit code {result.returncode}).",
              file=sys.stderr)
    return result.returncode if result.returncode >= 0 else 128 - result.returncode


if __name__ == "__main__":
    sys.exit(main())

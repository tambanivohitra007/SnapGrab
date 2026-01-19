#!/usr/bin/env python3
"""
SnapGrab - Facebook Video & Reel Downloader
A simple tool to download videos and reels from Facebook
Inspired by VidBee (https://github.com/nexmoe/VidBee)
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from typing import Optional, Dict, Any
import re

import click
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.panel import Panel
from rich.table import Table


__version__ = "1.0.0"

console = Console()


class SnapGrabConfig:
    """Configuration for SnapGrab"""

    # Quality to format mapping (based on resolution)
    QUALITY_MAP = {
        "best": "bestvideo+bestaudio",
        "good": "bestvideo[height<=720]+bestaudio",
        "normal": "bestvideo[height<=480]+bestaudio",
        "low": "bestvideo[height<=360]+bestaudio",
    }

    # Default output directory
    DEFAULT_OUTPUT = Path.home() / "Downloads" / "SnapGrab"

    # Facebook URL patterns
    FACEBOOK_DOMAINS = ["facebook.com", "fb.watch", "m.facebook.com"]

    @staticmethod
    def validate_facebook_url(url: str) -> bool:
        """Validate if URL is a Facebook URL"""
        return any(domain in url for domain in SnapGrabConfig.FACEBOOK_DOMAINS)


class FacebookDownloader:
    """Main downloader class for Facebook videos"""

    def __init__(self, output_dir: Optional[str] = None):
        self.output_dir = Path(output_dir or SnapGrabConfig.DEFAULT_OUTPUT)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def get_video_info(self, url: str) -> Optional[Dict[str, Any]]:
        """Fetch video information using yt-dlp"""
        try:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                progress.add_task(
                    description="[cyan]Fetching video information...", total=None
                )

                result = subprocess.run(
                    [
                        "yt-dlp",
                        "-j",  # JSON output
                        "--no-warnings",
                        url,
                    ],
                    capture_output=True,
                    text=True,
                    timeout=30,
                )

            if result.returncode != 0:
                console.print(
                    f"[red]❌ Failed to fetch video info: {result.stderr}[/red]"
                )
                return None

            info = json.loads(result.stdout)
            return info

        except subprocess.TimeoutExpired:
            console.print("[red]❌ Timeout: Video info request took too long[/red]")
            return None
        except json.JSONDecodeError:
            console.print("[red]❌ Failed to parse video information[/red]")
            return None
        except Exception as e:
            console.print(f"[red]❌ Error fetching video info: {str(e)}[/red]")
            return None

    def display_video_info(self, info: Dict[str, Any]) -> None:
        """Display formatted video information"""
        table = Table(title="📹 Video Information")
        table.add_column("Property", style="cyan")
        table.add_column("Value", style="green")

        # Extract relevant info
        title = info.get("title", "Unknown")
        uploader = info.get("uploader", "Unknown")
        duration = info.get("duration", 0)
        view_count = info.get("view_count", 0)

        # Format duration
        if duration:
            mins, secs = divmod(int(duration), 60)
            hrs, mins = divmod(mins, 60)
            duration_str = (
                f"{hrs}h {mins}m {secs}s" if hrs else f"{mins}m {secs}s"
            )
        else:
            duration_str = "Unknown"

        table.add_row("Title", title)
        table.add_row("Uploader", uploader)
        table.add_row("Duration", duration_str)
        if view_count:
            table.add_row("Views", f"{view_count:,}")

        # Available formats
        formats = info.get("formats", [])
        if formats:
            video_formats = [
                f for f in formats if f.get("vcodec") and f.get("vcodec") != "none"
            ]
            audio_formats = [
                f for f in formats if f.get("acodec") and f.get("acodec") != "none"
            ]

            max_resolution = "Unknown"
            if video_formats:
                heights = [f.get("height") for f in video_formats if f.get("height")]
                if heights:
                    max_resolution = f"{max(heights)}p"

            table.add_row("Max Resolution", max_resolution)
            table.add_row("Video Formats", str(len(video_formats)))
            table.add_row("Audio Formats", str(len(audio_formats)))

        console.print(table)

    def download(
        self,
        url: str,
        quality: str = "best",
        audio_only: bool = False,
        video_only: bool = False,
        output_format: str = "mp4",
        cookies: Optional[str] = None,
        filename_template: Optional[str] = None,
        keep_temp: bool = False,
    ) -> bool:
        """Download video from Facebook"""

        # Validate URL
        if not SnapGrabConfig.validate_facebook_url(url):
            console.print("[red]❌ Invalid Facebook URL[/red]")
            return False

        # Get video info first
        info = self.get_video_info(url)
        if not info:
            return False

        # Display video info
        self.display_video_info(info)

        # Build yt-dlp command
        args = ["yt-dlp"]

        # Format selection
        if audio_only:
            args.append("-x")  # Extract audio
            args.extend(["--audio-format", output_format])
        elif video_only:
            args.extend(
                ["-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"]
            )
        else:
            # Use quality map
            format_str = SnapGrabConfig.QUALITY_MAP.get(quality, "bestvideo+bestaudio")
            args.extend(["-f", format_str])

        # Output template
        if filename_template:
            args.extend(["-o", str(self.output_dir / filename_template)])
        else:
            args.extend(
                ["-o", str(self.output_dir / "%(title)s.%(ext)s")]
            )

        # Cookies
        if cookies:
            cookie_path = Path(cookies)
            if cookie_path.exists():
                args.extend(["--cookies", str(cookie_path)])
            else:
                console.print(f"[yellow]⚠️  Cookie file not found: {cookies}[/yellow]")

        # Additional options
        args.extend(
            [
                "--progress",
                "-q",  # Quiet output
                "--no-warnings",
            ]
        )

        # URL
        args.append(url)

        # Download with progress
        try:
            with Progress(
                SpinnerColumn(),
                BarColumn(),
                TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
                console=console,
            ) as progress:
                task = progress.add_task("[cyan]Downloading...", total=100)

                process = subprocess.Popen(
                    args,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    bufsize=1,
                )

                for line in process.stderr:
                    # Parse yt-dlp progress
                    if "[download]" in line:
                        # Extract percentage if available
                        match = re.search(r"(\d+\.?\d*)%", line)
                        if match:
                            try:
                                percent = float(match.group(1))
                                progress.update(task, completed=percent)
                            except ValueError:
                                pass

                process.wait()

                if process.returncode != 0:
                    console.print("[red]❌ Download failed[/red]")
                    return False

                progress.update(task, completed=100)

            console.print(
                f"[green]✅ Video saved to: {self.output_dir.resolve()}[/green]"
            )
            return True

        except KeyboardInterrupt:
            console.print("\n[yellow]⚠️  Download cancelled by user[/yellow]")
            return False
        except Exception as e:
            console.print(f"[red]❌ Error during download: {str(e)}[/red]")
            return False


def print_header():
    """Print SnapGrab header"""
    console.print(
        Panel(
            "[bold cyan]SnapGrab[/bold cyan] - [yellow]Facebook Video Downloader[/yellow]",
            expand=False,
            style="blue",
        )
    )


@click.command()
@click.argument("url")
@click.option(
    "-o",
    "--output",
    type=click.Path(),
    help="Output directory for downloaded videos",
)
@click.option(
    "-q",
    "--quality",
    type=click.Choice(["best", "good", "normal", "low"]),
    default="best",
    help="Video quality (default: best)",
)
@click.option(
    "--audio-only",
    is_flag=True,
    help="Download audio only",
)
@click.option(
    "--video-only",
    is_flag=True,
    help="Download video only",
)
@click.option(
    "--format",
    "output_format",
    type=click.Choice(["mp4", "mkv", "webm", "m4a", "mp3"]),
    default="mp4",
    help="Output format (default: mp4)",
)
@click.option(
    "--cookies",
    type=click.Path(exists=True),
    help="Path to cookies file for authentication",
)
@click.option(
    "-f",
    "--filename",
    "filename_template",
    help="Custom filename template (e.g., '%(uploader)s - %(title)s.%(ext)s')",
)
@click.option(
    "--keep-temp",
    is_flag=True,
    help="Keep temporary files",
)
@click.option(
    "--version",
    is_flag=True,
    help="Show version",
)
def main(
    url: str,
    output: Optional[str],
    quality: str,
    audio_only: bool,
    video_only: bool,
    output_format: str,
    cookies: Optional[str],
    filename_template: Optional[str],
    keep_temp: bool,
    version: bool,
):
    """
    SnapGrab - Download videos and reels from Facebook

    Usage:
        python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID"
        python snapgrab.py "https://www.facebook.com/reel/VIDEO_ID" -q good
        python snapgrab.py URL --audio-only --format mp3
    """

    print_header()

    if version:
        console.print(f"SnapGrab v{__version__}")
        return

    # Validate inputs
    if audio_only and video_only:
        console.print("[red]❌ Cannot use both --audio-only and --video-only[/red]")
        sys.exit(1)

    # Check yt-dlp installation
    try:
        subprocess.run(
            ["yt-dlp", "--version"],
            capture_output=True,
            timeout=5,
        )
    except FileNotFoundError:
        console.print("[red]❌ yt-dlp not found. Install with: pip install -U yt-dlp[/red]")
        sys.exit(1)

    # Create downloader and download
    downloader = FacebookDownloader(output_dir=output)
    success = downloader.download(
        url=url,
        quality=quality,
        audio_only=audio_only,
        video_only=video_only,
        output_format=output_format,
        cookies=cookies,
        filename_template=filename_template,
        keep_temp=keep_temp,
    )

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()

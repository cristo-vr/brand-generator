#!/usr/bin/env python3
"""Synchronous KIE AI nano-banana-pro image generator for the brand-generator skill.

Creates a KIE task without a callback URL (synchronous mode), polls until the
task reaches a terminal state, then downloads the resulting image to the output
path. One call generates one image. The skill orchestrates the batch and the
spend confirmation; this script just generates.

Usage:
    python generate_image.py \\
        --prompt "..." \\
        --output "brand-packs/acme/assets/mood-01.png" \\
        [--aspect-ratio 16:9] \\
        [--resolution 2K] \\
        [--reference path/to/ref.png ...] \\
        [--timeout 180]

Exit codes:
    0  success, image downloaded
    1  KIE API error or bad input
    2  task failed (state=fail)
    3  timeout waiting for completion
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv, find_dotenv

# Resolve .env from the current working directory upward, so this script works
# no matter where it is invoked from (repo root, the skill folder, etc.).
_dotenv_path = find_dotenv(usecwd=True)
if _dotenv_path:
    load_dotenv(_dotenv_path)
else:
    # Fall back to walking up from this file toward a repo root .env.
    for parent in Path(__file__).resolve().parents:
        candidate = parent / ".env"
        if candidate.exists():
            load_dotenv(candidate)
            break

KIE_API_BASE = "https://api.kie.ai"
DEFAULT_MODEL = "nano-banana-pro"
DEFAULT_ASPECT_RATIO = "16:9"
DEFAULT_RESOLUTION = "2K"
POLL_INTERVAL_SECONDS = 5


def _api_key() -> str:
    key = os.environ.get("KIE_API_KEY")
    if not key:
        print(
            "ERROR: KIE_API_KEY not set. Copy .env.example to .env and add your "
            "key (the /brand-generator skill walks you through getting one).",
            file=sys.stderr,
        )
        sys.exit(1)
    return key


def _file_to_data_url(path: Path) -> str:
    """Convert a local image file to a data URL for KIE image_input."""
    if not path.exists():
        raise FileNotFoundError(f"Reference image not found: {path}")
    ext = path.suffix.lower().lstrip(".")
    if ext == "jpg":
        ext = "jpeg"
    mime = f"image/{ext}"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def create_task(
    prompt: str,
    aspect_ratio: str,
    resolution: str,
    image_inputs: list[str] | None = None,
) -> str:
    """Create a KIE task and return the task ID."""
    body = {
        "model": DEFAULT_MODEL,
        # No callBackUrl, so this is synchronous polling mode.
        "input": {
            "prompt": prompt,
            "aspect_ratio": aspect_ratio,
            "resolution": resolution,
            "output_format": "png",
        },
    }
    if image_inputs:
        body["input"]["image_input"] = image_inputs

    r = requests.post(
        f"{KIE_API_BASE}/api/v1/jobs/createTask",
        headers={
            "Authorization": f"Bearer {_api_key()}",
            "Content-Type": "application/json",
        },
        json=body,
        timeout=30,
    )
    if not r.ok:
        print(f"ERROR: createTask HTTP {r.status_code}: {r.text}", file=sys.stderr)
        sys.exit(1)

    payload = r.json()
    if payload.get("code") != 200:
        print(
            f"ERROR: createTask returned code {payload.get('code')}: {payload.get('msg')}",
            file=sys.stderr,
        )
        sys.exit(1)

    task_id = payload["data"]["taskId"]
    print(f"  task created: {task_id}", file=sys.stderr)
    return task_id


def poll_task(task_id: str, timeout: int) -> dict:
    """Poll task status until a terminal state or timeout. Return the task data."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        r = requests.get(
            f"{KIE_API_BASE}/api/v1/jobs/recordInfo",
            params={"taskId": task_id},
            headers={"Authorization": f"Bearer {_api_key()}"},
            timeout=15,
        )
        if not r.ok:
            print(f"  poll HTTP {r.status_code}: {r.text}", file=sys.stderr)
            time.sleep(POLL_INTERVAL_SECONDS)
            continue

        payload = r.json()
        if payload.get("code") != 200:
            print(f"  poll error: {payload.get('msg')}", file=sys.stderr)
            time.sleep(POLL_INTERVAL_SECONDS)
            continue

        data = payload["data"]
        state = data.get("state", "unknown")
        print(f"  state: {state}", file=sys.stderr)

        if state == "success":
            return data
        if state == "fail":
            print(
                f"ERROR: task failed: {data.get('failCode')} - {data.get('failMsg')}",
                file=sys.stderr,
            )
            sys.exit(2)

        time.sleep(POLL_INTERVAL_SECONDS)

    print(f"ERROR: task {task_id} did not complete within {timeout}s", file=sys.stderr)
    sys.exit(3)


def download_image(task_data: dict, output_path: Path) -> None:
    """Parse the task resultJson and download the first image to output_path."""
    result_json = task_data.get("resultJson")
    if not result_json:
        print("ERROR: task succeeded but resultJson is empty", file=sys.stderr)
        sys.exit(2)

    try:
        result = json.loads(result_json)
    except json.JSONDecodeError as e:
        print(f"ERROR: could not parse resultJson: {e}", file=sys.stderr)
        sys.exit(2)

    # KIE returns result URLs in a few shapes; cover the common ones.
    urls = result.get("resultUrls") or result.get("urls") or []
    if not urls and isinstance(result, list):
        urls = result
    if not urls:
        print(f"ERROR: no image URLs in result: {result_json[:500]}", file=sys.stderr)
        sys.exit(2)

    image_url = urls[0]
    print(f"  downloading: {image_url}", file=sys.stderr)

    img_response = requests.get(image_url, timeout=60)
    img_response.raise_for_status()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(img_response.content)
    print(f"  saved: {output_path} ({len(img_response.content):,} bytes)", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate one brand image via KIE AI nano-banana-pro."
    )
    parser.add_argument("--prompt", required=True, help="Image generation prompt")
    parser.add_argument("--output", required=True, help="Output PNG path")
    parser.add_argument(
        "--aspect-ratio",
        default=DEFAULT_ASPECT_RATIO,
        help="Aspect ratio, for example 16:9, 1:1, 4:5 (default: 16:9)",
    )
    parser.add_argument(
        "--resolution",
        default=DEFAULT_RESOLUTION,
        help="Resolution (default: 2K)",
    )
    parser.add_argument(
        "--reference",
        action="append",
        default=[],
        help="Path to a reference image (can be repeated)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=180,
        help="Max seconds to wait for completion (default: 180)",
    )
    args = parser.parse_args()

    output_path = Path(args.output)

    image_inputs: list[str] = []
    for ref in args.reference:
        ref_path = Path(ref)
        try:
            image_inputs.append(_file_to_data_url(ref_path))
        except Exception as e:
            print(f"ERROR: could not load reference {ref}: {e}", file=sys.stderr)
            sys.exit(1)

    print(f"Generating image -> {output_path}", file=sys.stderr)
    print(f"  prompt: {args.prompt[:120]}...", file=sys.stderr)

    task_id = create_task(
        prompt=args.prompt,
        aspect_ratio=args.aspect_ratio,
        resolution=args.resolution,
        image_inputs=image_inputs or None,
    )

    task_data = poll_task(task_id, timeout=args.timeout)
    download_image(task_data, output_path)

    print(str(output_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

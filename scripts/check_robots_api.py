"""Capture HTTP evidence for robots.txt on the official API hostnames."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

HOSTS = (
    "api.openaq.org",
    "archive-api.open-meteo.com",
    "api.open-meteo.com",
    "firms.modaps.eosdis.nasa.gov",
)
MAX_BYTES = 512_000


def check(host):
    url = f"https://{host}/robots.txt"
    record = {"url": url, "checked_at_utc": datetime.now(timezone.utc).isoformat()}
    request = Request(url, headers={"User-Agent": "PM25-Robots-Audit/1.0"})
    try:
        with urlopen(request, timeout=10) as response:
            content = response.read(MAX_BYTES + 1)
            record.update(
                http_status=response.status,
                final_url=response.geturl(),
                content_type=response.headers.get("Content-Type"),
                body=content[:MAX_BYTES].decode("utf-8", errors="replace"),
                truncated=len(content) > MAX_BYTES,
            )
    except HTTPError as error:
        record.update(http_status=error.code, final_url=error.geturl(), error="HTTPError")
        error.close()
    except (URLError, TimeoutError) as error:
        record.update(http_status=None, error=type(error).__name__, detail=str(error))
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("ROBOTS_API.json"))
    args = parser.parse_args()
    records = [check(host) for host in HOSTS]
    args.output.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()

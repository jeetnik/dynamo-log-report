import json
from collections import Counter
from pathlib import Path

INPUT_PATH = Path("/app/access.log")
OUTPUT_PATH = Path("/app/report.json")


def parse_request_target(line: str) -> str:
    """Return the request target from an Apache-style quoted request field."""
    quoted_parts = line.split('"')
    if len(quoted_parts) < 3:
        raise ValueError(f"record has no quoted HTTP request: {line!r}")

    request_parts = quoted_parts[1].split()
    if len(request_parts) < 2:
        raise ValueError(f"malformed HTTP request: {quoted_parts[1]!r}")

    return request_parts[1]


def main() -> None:
    path_counts: Counter[str] = Counter()
    unique_ips: set[str] = set()
    total_requests = 0

    with INPUT_PATH.open(encoding="utf-8") as log_file:
        for raw_line in log_file:
            line = raw_line.strip()
            if not line:
                continue

            fields = line.split()
            if not fields:
                continue

            total_requests += 1
            unique_ips.add(fields[0])
            path_counts[parse_request_target(line)] += 1

    if not path_counts:
        raise ValueError("the access log contains no non-empty request records")

    # Lexicographic ordering makes the oracle deterministic if a tie occurs.
    top_path = min(path_counts, key=lambda path: (-path_counts[path], path))

    report = {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }

    with OUTPUT_PATH.open("w", encoding="utf-8") as output_file:
        json.dump(report, output_file, indent=2, sort_keys=True)
        output_file.write("\n")


if __name__ == "__main__":
    main()

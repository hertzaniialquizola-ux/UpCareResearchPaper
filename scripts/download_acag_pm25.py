"""
download_acag_pm25.py

Pulls ACAG (Atmospheric Composition Analysis Group, Washington University in
St. Louis) satellite-derived surface PM2.5 data for the Philippines, to use
as comparison/reference data for validating the UP CARe low-cost sensor
network.

Source: public AWS Open Data bucket `satpmdata` (no AWS account or
credentials needed — anonymous/unsigned access). Confirmed reachable via:
    aws s3 ls --no-sign-request s3://satpmdata/
or browsable at:
    http://satpmdata.s3-website-us-east-1.amazonaws.com/
Registry page: https://registry.opendata.aws/surface-pm2-5-v6gl/
ACAG dataset home: https://sites.wustl.edu/acag/datasets/surface-pm2-5-archive/

IMPORTANT — run this on your own machine, not in a cloud session:
This script needs `boto3` (pip install boto3) and network access to AWS S3.

WHY THIS SCRIPT HAS A "discover" MODE:
The exact internal folder/file naming inside the bucket (e.g. whether it's
organized by product version like V6.GL.02.04 vs V6GL03, by year, or by
both) could not be confirmed without direct bucket access, which this
environment doesn't have. Rather than guess and risk downloading the wrong
files (the same mistake that caused zip corruption debugging pain on the
ozone pipeline), this script first LISTS what's actually in the bucket so
you can see real key names before downloading anything.

USAGE:
    python download_acag_pm25.py --discover
        Lists top-level prefixes/keys in the bucket. Run this FIRST.
        Paste the output back to Claude if the structure isn't obvious —
        the --pattern flag below will need adjusting to match reality.

    python download_acag_pm25.py --discover --prefix "V6GL03/"
        Lists keys under a specific prefix, once --discover (no prefix)
        shows you what top-level prefixes exist.

    python download_acag_pm25.py --download --pattern "V6GL03.*Global.*{year}" \\
        --years 2013-2025 --out ../data/raw/acag
        Downloads files matching the given regex pattern (with {year}
        substituted) for each year in the range, into data/raw/acag/.
        Adjust --pattern based on what --discover shows you.

Once downloaded, a second script (not yet written) will clip these global
files to the Philippines bounding box and, once sensor site coordinates are
known, extract values at/near each UP CARe sensor location for the
validation comparison. That clipping step is deliberately not written yet —
it depends on the actual file structure/resolution discovered here.
"""

import argparse
import os
import re
import sys

try:
    import boto3
    from botocore import UNSIGNED
    from botocore.config import Config
except ImportError:
    print(
        "Missing dependency. Run: pip install boto3\n"
        "(boto3 is AWS's official Python SDK; UNSIGNED config below means "
        "no AWS account or credentials are needed for this public bucket.)"
    )
    sys.exit(1)

BUCKET = "satpmdata"


def get_client():
    return boto3.client("s3", config=Config(signature_version=UNSIGNED))


def discover(prefix, max_keys=200):
    """List keys/prefixes in the bucket so we can see the real structure
    before writing any download logic that assumes a naming convention."""
    client = get_client()
    print(f"Listing s3://{BUCKET}/{prefix!r} (delimiter='/', max {max_keys} keys)\n")

    paginator = client.get_paginator("list_objects_v2")
    count = 0
    for page in paginator.paginate(Bucket=BUCKET, Prefix=prefix, Delimiter="/"):
        for cp in page.get("CommonPrefixes", []):
            print(f"  [DIR]  {cp['Prefix']}")
        for obj in page.get("Contents", []):
            size_mb = obj["Size"] / (1024 * 1024)
            print(f"  [FILE] {obj['Key']}  ({size_mb:.1f} MB)")
            count += 1
        if count >= max_keys:
            print(f"\n...stopped after {max_keys} files, narrow --prefix to see more.")
            break

    if count == 0:
        print(
            "No files listed directly under this prefix (only [DIR] entries, if any, "
            "shown above). Try again with --prefix set to one of the [DIR] paths shown."
        )


def parse_years(years_arg):
    if "-" in years_arg:
        start, end = years_arg.split("-")
        return list(range(int(start), int(end) + 1))
    return [int(y) for y in years_arg.split(",")]


def download(pattern, years, out_dir, prefix=""):
    os.makedirs(out_dir, exist_ok=True)
    client = get_client()
    paginator = client.get_paginator("list_objects_v2")

    for year in years:
        year_pattern = pattern.format(year=year)
        regex = re.compile(year_pattern)
        matched = []

        for page in paginator.paginate(Bucket=BUCKET, Prefix=prefix):
            for obj in page.get("Contents", []):
                if regex.search(obj["Key"]):
                    matched.append(obj["Key"])

        if not matched:
            print(f"[{year}] No keys matched pattern {year_pattern!r} under prefix {prefix!r}. "
                  f"Run --discover to check the actual key names.")
            continue

        for key in matched:
            local_path = os.path.join(out_dir, os.path.basename(key))
            if os.path.exists(local_path):
                print(f"[{year}] Already have {local_path}, skipping.")
                continue
            print(f"[{year}] Downloading {key} -> {local_path}")
            client.download_file(BUCKET, key, local_path)

    print("\nDone. Verify file sizes look reasonable before trusting them "
          "(a truncated download can look like a valid file with a small size).")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--discover", action="store_true", help="List bucket contents instead of downloading")
    parser.add_argument("--download", action="store_true", help="Download files matching --pattern")
    parser.add_argument("--prefix", default="", help="S3 key prefix to list or search under")
    parser.add_argument("--pattern", default=r"{year}",
                         help="Regex pattern to match keys; use {year} as a placeholder")
    parser.add_argument("--years", default="2013-2025", help="e.g. 2013-2025 or 2013,2015,2020")
    parser.add_argument("--out", default="../data/raw/acag", help="Local output directory")
    args = parser.parse_args()

    if args.discover:
        discover(args.prefix)
    elif args.download:
        years = parse_years(args.years)
        download(args.pattern, years, args.out, args.prefix)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

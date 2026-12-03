"""Timestamp every commitment file with public RFC 3161 timestamp authorities.

    venv/bin/python scripts/timestamp_commitments.py [--commitments commitments/]

For each commitment JSON: builds an RFC 3161 timestamp query over the file's
bytes, requests timestamp tokens from two authorities (DigiCert, Sectigo),
stores the tokens beside the file (<name>.tsr, <name>.sectigo.tsr) and prints
each authority's signed timestamp. The tokens prove the commitment root existed
at that time, independent of Mate's own clocks or git history.
"""
from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys

COMMITMENTS = pathlib.Path(__file__).resolve().parent.parent / "commitments"
TSAS = {
    "digicert": ("http://timestamp.digicert.com", ".tsr"),
    "sectigo": ("http://timestamp.sectigo.com", ".sectigo.tsr"),
}


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def timestamp_file(path: pathlib.Path, out_dir: pathlib.Path):
    query = out_dir / (path.name + ".tsq")
    token = run(["openssl", "ts", "-query", "-data", str(path), "-sha256", "-cert", "-no_nonce", "-out", str(query)])
    if token.returncode:
        print(f"  query failed: {token.stderr.strip()}")
        return
    for name, (url, suffix) in TSAS.items():
        reply = run(["curl", "-s", "-S", "-H", "Content-Type: application/timestamp-query",
                     "--data-binary", f"@{query}", url, "-o", str(out_dir / (path.name + suffix)),
                     "--max-time", "60"])
        if reply.returncode:
            print(f"  {name}: request failed: {reply.stderr.strip()}")
            continue
        info = run(["openssl", "ts", "-reply", "-in", str(out_dir / (path.name + suffix)), "-text"])
        line = next((l.strip() for l in (info.stdout or "").splitlines() if "Time stamp:" in l), None)
        ok = run(["openssl", "ts", "-verify", "-data", str(path), "-in", str(out_dir / (path.name + suffix)),
                  "-CAfile", "/etc/ssl/cert.pem"])
        status = "verified" if "OK" in (ok.stdout + ok.stderr) else "UNVERIFIED"
        print(f"  {name}: {line} [{status}]" if line else f"  {name}: no token [{status}]")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--commitments", default=str(COMMITMENTS))
    args = parser.parse_args()
    cdir = pathlib.Path(args.commitments)
    for path in sorted(cdir.glob("*.json")):
        print(path.name)
        timestamp_file(path, cdir)
    print("\nVerify later with:")
    print("  openssl ts -verify -data <commitment.json> -in <commitment.json>.tsr -CAfile /etc/ssl/cert.pem")


if __name__ == "__main__":
    sys.exit(main())

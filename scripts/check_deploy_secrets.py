#!/usr/bin/env python3
"""Reject credential-shaped content in the approved deployment output.

The site is static, so a secret can only leak by being pasted into a page that
is on the deployment manifest.  This gate reads the built output directory
only.  It never scans the repository, the restricted IndexNow key file or the
restricted original Money Tools content, and it never prints a matched value:
findings carry a path, a line number, a category and a length.

Public site-ownership tokens (Google, Bing, Impact, Yandex, Facebook, Pinterest,
Ahrefs) are explicitly allowed: they are designed to be published.

Usage:

    python scripts/check_deploy_secrets.py --output /path/to/built/output

Exit status is 0 when the output is clean, 1 when a finding exists, and 2 on a
usage or boundary error.
"""

import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "scripts", "deploy_manifest.txt")

TEXT_EXTENSIONS = {".html", ".htm", ".css", ".js", ".mjs", ".svg", ".txt", ".xml"}
FORBIDDEN_SUFFIXES = (
    ".bak", ".env", ".json", ".log", ".map", ".md", ".pem", ".py",
    ".yaml", ".yml", ".key",
)
KEY_FILE = re.compile(r"^[0-9a-fA-F]{32,}\.txt$")

PREFIXES = (
    ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{16,}")),
    ("anthropic_key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{16,}")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}")),
    ("aws_access_key_id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github_token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})")),
    ("stripe_live_key", re.compile(r"\b(?:sk|pk|rk)_live_[A-Za-z0-9]{16,}")),
    ("slack_token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("sendgrid_key", re.compile(r"\bSG[.][A-Za-z0-9_-]{16,}[.][A-Za-z0-9_-]{16,}")),
    ("resend_key", re.compile(r"\bre_[A-Za-z0-9]{16,}")),
    ("huggingface_token", re.compile(r"\bhf_[A-Za-z0-9]{20,}")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}[.][A-Za-z0-9_-]{10,}")),
    ("mapbox_token", re.compile(r"\bpk[.][A-Za-z0-9_-]{20,}")),
    ("cloudinary_url", re.compile(r"cloudinary://[0-9]+:[A-Za-z0-9_-]+@")),
    ("twilio_key", re.compile(r"\bSK[0-9a-fA-F]{32}\b")),
    ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
)
ASSIGNMENT = re.compile(
    r"(?i)\b(api[_-]?key|apikey|access[_-]?token|auth[_-]?token|secret[_-]?key|"
    r"client[_-]?secret|password|passwd)\b\s*[:=]\s*[\"'`]([^\"'`\n]{12,200})[\"'`]"
)
BEARER = re.compile(r"(?i)\bBearer\s+([A-Za-z0-9._-]{16,})")
PLACEHOLDER = re.compile(r"(?i)^(your|my|example|sample|test|demo|placeholder|xxx+|changeme|replace|insert|todo|<|[$][{]|process[.]env|import[.]meta)")

VERIFICATION_NAMES = {
    "google-site-verification",
    "msvalidate.01",
    "impact-site-verification",
    "yandex-verification",
    "facebook-domain-verification",
    "p:domain_verify",
    "ahrefs-site-verification",
}
META_TAG = re.compile(r"<meta\s+[^>]*>", re.I)
META_NAME = re.compile(r"(?i)\bname\s*=\s*[\"']([^\"']+)[\"']")
META_VALUE = re.compile(r"(?i)(\b(?:content|value)\s*=\s*[\"'])[^\"']*([\"'])")


class GateError(Exception):
    pass


def read_manifest():
    try:
        with open(MANIFEST, encoding="utf-8") as handle:
            paths = [line.strip() for line in handle if line.strip()]
    except OSError as error:
        raise GateError("cannot read manifest: %s" % error)
    if len(paths) != len(set(paths)):
        raise GateError("manifest contains duplicate paths")
    return paths


def mask_public_verification(line):
    """Return (masked_line, allowed_token_count) for site-ownership metas."""
    allowed = 0

    def replace_tag(match):
        nonlocal allowed
        tag = match.group(0)
        name = META_NAME.search(tag)
        if not name or name.group(1).strip().lower() not in VERIFICATION_NAMES:
            return tag
        masked, count = META_VALUE.subn(r"\1<public-verification-token>\2", tag)
        if count:
            allowed += 1
            return masked
        return tag

    return META_TAG.sub(replace_tag, line), allowed


def scan_line(line):
    findings = []
    masked, allowed = mask_public_verification(line)
    for kind, pattern in PREFIXES:
        for match in pattern.finditer(masked):
            value = match.group(0)
            if PLACEHOLDER.match(value):
                continue
            findings.append((kind, len(value)))
    match = ASSIGNMENT.search(masked)
    if match and not PLACEHOLDER.match(match.group(2)):
        findings.append(("assigned_" + match.group(1).lower(), len(match.group(2))))
    match = BEARER.search(masked)
    if match and not PLACEHOLDER.match(match.group(1)):
        findings.append(("bearer_token", len(match.group(1))))
    return findings, allowed


def walk_output(output):
    files = []
    for directory, dirnames, filenames in os.walk(output):
        dirnames.sort()
        for filename in sorted(filenames):
            full = os.path.join(directory, filename)
            files.append(os.path.relpath(full, output).replace(os.sep, "/"))
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Reject credential-shaped content in the deployment output."
    )
    parser.add_argument("--output", required=True, help="built output directory")
    args = parser.parse_args(argv)

    output = os.path.abspath(args.output)
    if not os.path.isdir(output):
        print("ERROR: output is not a directory: %s" % output, file=sys.stderr)
        return 2
    try:
        common = os.path.commonpath([os.path.abspath(ROOT), output])
    except ValueError:
        common = None
    if common == os.path.abspath(ROOT):
        print("ERROR: refusing to scan inside the project tree", file=sys.stderr)
        return 2

    try:
        manifest = set(read_manifest())
    except GateError as error:
        print("ERROR: %s" % error, file=sys.stderr)
        return 2

    present = walk_output(output)
    present_set = set(present)
    findings = []
    for rel in sorted(manifest - present_set):
        findings.append((rel, 0, "missing_from_output", 0))
    for rel in sorted(present_set - manifest):
        findings.append((rel, 0, "not_on_manifest", 0))
    for rel in present:
        if os.path.basename(rel).endswith(FORBIDDEN_SUFFIXES) or rel.endswith(FORBIDDEN_SUFFIXES):
            findings.append((rel, 0, "forbidden_file_type", 0))
        if KEY_FILE.match(os.path.basename(rel)):
            findings.append((rel, 0, "key_shaped_filename", 0))

    scanned = 0
    allowed_tokens = 0
    for rel in present:
        if os.path.splitext(rel)[1].lower() not in TEXT_EXTENSIONS:
            continue
        full = os.path.join(output, rel.replace("/", os.sep))
        try:
            data = open(full, "rb").read(4_000_000)
        except OSError as error:
            print("ERROR: cannot read %s: %s" % (rel, error), file=sys.stderr)
            return 2
        if b"\x00" in data:
            continue
        text = data.decode("utf-8", "replace")
        scanned += 1
        for number, line in enumerate(text.split("\n"), 1):
            line_findings, allowed = scan_line(line)
            allowed_tokens += allowed
            for kind, length in line_findings:
                findings.append((rel, number, kind, length))

    print("scanned %d text files of %d output files" % (scanned, len(present)))
    print("public verification tokens allowed: %d" % allowed_tokens)
    print("findings: %d" % len(findings))
    for rel, number, kind, length in findings:
        if number:
            print("  %s:%d %s len=%d" % (rel, number, kind, length))
        else:
            print("  %s %s" % (rel, kind))
    if findings:
        print("FAIL: credential-shaped content or a boundary violation was found")
        return 1
    print("OK: no credential-shaped content found in the deployment output")
    return 0


if __name__ == "__main__":
    sys.exit(main())

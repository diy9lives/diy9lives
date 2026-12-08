#!/usr/bin/env python3
"""Assemble and verify the exact 161-file public deployment output.

The site is a static tree with no build step, so a deployment boundary has to
be explicit.  This script copies only the paths listed in
``scripts/deploy_manifest.txt`` into an empty directory outside the project
and refuses anything else.  It never opens, reads, hashes or copies a file
that is not on the manifest.

Usage::

    python scripts/build_deploy_output.py --output /path/to/new/directory
    python scripts/build_deploy_output.py --check --output /path/to/directory

Exit status is 0 only when the output contains exactly the 161 approved files,
each byte-identical to its source.  The output directory must be outside the
project tree so it cannot be picked up as another deployment source.
"""

import argparse
import hashlib
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "scripts", "deploy_manifest.txt")

EXPECTED_TOTAL = 163
EXPECTED_COUNTS = {
    "root_html": 85,
    "js": 1,
    "guides": 22,
    "screenshots": 45,
    "root_assets": 7,
    "seo": 3,
}
ROOT_ASSET_EXTENSIONS = (".png", ".svg", ".ico")
SEO_FILES = {"sitemap.xml", "robots.txt", "ads.txt"}
FORBIDDEN_SEGMENTS = {
    ".cloud-attachments",
    ".freebuff",
    ".git",
    "__pycache__",
    "node_modules",
    "qa-p18",
    "qa-p19",
    "qa-p26",
    "scripts",
}
FORBIDDEN_SUFFIXES = (
    ".bak",
    ".env",
    ".json",
    ".log",
    ".map",
    ".md",
    ".py",
    ".yaml",
    ".yml",
)
KEY_FILE = re.compile(r"^[0-9a-f]{32}\.txt$")


class BuildError(Exception):
    """A refusal or verification failure."""


def fail(message):
    raise BuildError(message)


def classify(rel):
    """Return the approved category for a relative path, or refuse it."""
    if "/" not in rel and rel.endswith(".html"):
        return "root_html"
    parts = rel.split("/")
    if len(parts) == 2 and parts[0] == "guides" and rel.endswith(".html"):
        return "guides"
    if len(parts) == 2 and parts[0] == "js" and rel.endswith(".js"):
        return "js"
    if (
        len(parts) == 3
        and parts[0] == "img"
        and parts[1] == "screens"
        and rel.endswith(".webp")
    ):
        return "screenshots"
    if "/" not in rel and rel.endswith(ROOT_ASSET_EXTENSIONS):
        return "root_assets"
    if rel in SEO_FILES:
        return "seo"
    fail("path is outside the approved deployment categories: %s" % rel)


def validate(rel):
    """Refuse unsafe or unapproved manifest paths before touching the disk."""
    if not rel or rel != rel.strip():
        fail("blank or space-padded manifest line")
    if "\\" in rel or ":" in rel or rel.startswith("/"):
        fail("absolute or Windows-style manifest path: %s" % rel)
    parts = rel.split("/")
    if any(part in ("", ".", "..") for part in parts):
        fail("empty, current or parent directory in manifest path: %s" % rel)
    if any(part.startswith(".") for part in parts):
        fail("hidden path segment in manifest: %s" % rel)
    if any(part in FORBIDDEN_SEGMENTS for part in parts[:-1]):
        fail("internal directory in manifest: %s" % rel)
    if KEY_FILE.match(parts[-1]):
        fail("IndexNow-key-shaped file in manifest")
    if rel.endswith(FORBIDDEN_SUFFIXES):
        fail("internal file type in manifest: %s" % rel)
    if rel.endswith(".txt") and rel not in SEO_FILES:
        fail("unapproved text file in manifest: %s" % rel)
    return classify(rel)


def read_manifest():
    """Read, validate and count the exact expected-file manifest."""
    if not os.path.isfile(MANIFEST):
        fail("manifest not found: %s" % MANIFEST)
    with open(MANIFEST, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    if "\r" in text:
        fail("manifest must use LF line endings")
    rels = [line for line in text.split("\n") if line]
    if len(rels) != len(set(rels)):
        fail("manifest contains duplicate paths")
    counts = {name: 0 for name in EXPECTED_COUNTS}
    for rel in rels:
        counts[validate(rel)] += 1
    if len(rels) != EXPECTED_TOTAL:
        fail("manifest has %d paths, expected %d" % (len(rels), EXPECTED_TOTAL))
    if counts != EXPECTED_COUNTS:
        fail("manifest category counts are %s, expected %s" % (counts, EXPECTED_COUNTS))
    return rels


def source_path(rel):
    """Resolve an approved path and refuse symlinks or escapes."""
    path = os.path.join(ROOT, *rel.split("/"))
    real_root = os.path.realpath(ROOT)
    real_path = os.path.realpath(path)
    try:
        inside = os.path.commonpath([real_root, real_path]) == real_root
    except ValueError:
        inside = False
    if not inside:
        fail("path escapes the project root: %s" % rel)
    if os.path.islink(path):
        fail("symlink source is not allowed: %s" % rel)
    if not os.path.isfile(path):
        fail("manifest path is not a regular file: %s" % rel)
    return path


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def tree_digest(out, rels):
    digest = hashlib.sha256()
    for rel in sorted(rels):
        path = os.path.join(out, *rel.split("/"))
        digest.update(("%s  %s\n" % (sha256(path), rel)).encode("utf-8"))
    return digest.hexdigest()


def verify(out, rels=None):
    """Prove the output contains exactly the manifest files, byte for byte."""
    rels = rels if rels is not None else read_manifest()
    out = os.path.abspath(out)
    if not os.path.isdir(out):
        fail("output directory missing: %s" % out)
    found = []
    directories = set()
    for dirpath, dirnames, filenames in os.walk(out):
        dirnames.sort()
        filenames.sort()
        for name in dirnames:
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, out).replace(os.sep, "/")
            if os.path.islink(path):
                fail("symlinked directory in output: %s" % rel)
            directories.add(rel)
        for name in filenames:
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, out).replace(os.sep, "/")
            if os.path.islink(path):
                fail("symlinked file in output: %s" % rel)
            found.append(rel)
    expected = sorted(rels)
    if sorted(found) != expected:
        missing = sorted(set(rels) - set(found))
        extra = sorted(set(found) - set(rels))
        fail(
            "output does not match the manifest; missing=%s extra=%s"
            % (missing[:5], extra[:5])
        )
    expected_directories = {"guides", "img", "img/screens"}
    if directories != expected_directories:
        fail(
            "output directories are %s, expected %s"
            % (sorted(directories), sorted(expected_directories))
        )
    total = 0
    for rel in rels:
        src = source_path(rel)
        dst = os.path.join(out, *rel.split("/"))
        if os.path.getsize(src) != os.path.getsize(dst):
            fail("size mismatch: %s" % rel)
        if sha256(src) != sha256(dst):
            fail("hash mismatch: %s" % rel)
        total += os.path.getsize(src)
    return len(found), total


def build(out):
    """Build a fresh output directory, then run the full verification."""
    rels = read_manifest()
    out = os.path.abspath(out)
    real_root = os.path.realpath(ROOT)
    real_out = os.path.realpath(out)
    try:
        inside_project = os.path.commonpath([real_root, real_out]) == real_root
    except ValueError:
        inside_project = False
    if inside_project:
        fail("output directory must be outside the project tree: %s" % out)
    if os.path.exists(out) and (not os.path.isdir(out) or os.listdir(out)):
        fail("output directory must be absent or empty: %s" % out)
    os.makedirs(out, exist_ok=True)
    for rel in rels:
        src = source_path(rel)
        dst = os.path.join(out, *rel.split("/"))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        if os.path.getsize(src) != os.path.getsize(dst):
            fail("size mismatch after copy: %s" % rel)
        if sha256(src) != sha256(dst):
            fail("hash mismatch after copy: %s" % rel)
    count, total = verify(out, rels)
    print("built %d files (%d bytes) in %s" % (count, total, out))
    print("manifest sha256: %s" % sha256(MANIFEST))
    print("output content sha256: %s" % tree_digest(out, rels))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Build and verify the exact public deployment output."
    )
    parser.add_argument(
        "--output",
        default=os.path.join(tempfile.gettempdir(), "diy9lives-deploy-output"),
        help="output directory outside the project tree (default: a temp directory)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify an existing output directory instead of building a new one",
    )
    args = parser.parse_args(argv)
    try:
        if args.check:
            rels = read_manifest()
            count, total = verify(args.output, rels)
            print("verified %d files (%d bytes) in %s" % (count, total, os.path.abspath(args.output)))
            print("manifest sha256: %s" % sha256(MANIFEST))
            print("output content sha256: %s" % tree_digest(args.output, rels))
        else:
            build(args.output)
    except BuildError as error:
        print("ERROR: %s" % error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

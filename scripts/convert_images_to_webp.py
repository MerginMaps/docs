#!/usr/bin/env python3
"""
Convert JPG/PNG/GIF images in src/ to WebP and update the references to them.

  JPG/JPEG -> lossless WebP if that is no bigger than the JPG, otherwise
              lossy WebP at quality 90 (visually identical, much smaller)
  PNG      -> lossless WebP (pixel-identical, transparency kept)
  GIF      -> lossless animated WebP (frames and timing kept); a GIF stays
              GIF if WebP would be bigger

The colour profile (ICC) is kept. Other metadata (EXIF/XMP) is dropped.
SVG and ICO files are not touched. Images in src/public/ are not converted:
they are served at fixed URLs (e.g. /docs/banner-full.png) that may be linked
from outside the docs.

References are updated in .md, .vue, .ts, .mts, .js, .css and .scss files under
src/. A reference is updated only when it resolves to a converted file:
relative paths resolve against the referencing file, paths starting with "/"
resolve against src/public/, and bare file names (as used by <PublicImage src="...">)
are also tried against src/public/.

Requires the libwebp tools `cwebp` and `gif2webp`:
  macOS:  brew install webp
  Ubuntu: sudo apt install webp

Usage:
  python3 scripts/convert_images_to_webp.py                  # all images in src/
  python3 scripts/convert_images_to_webp.py src/field/a.png  # only these files
  python3 scripts/convert_images_to_webp.py --keep-originals # do not delete originals
  python3 scripts/convert_images_to_webp.py --check          # list JPG/PNG still to convert, change nothing
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import urllib.parse

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(REPO, "src")
PUBLIC = os.path.join(SRC, "public")
CONVERT_EXT = (".jpg", ".jpeg", ".png", ".gif")
TEXT_EXT = (".md", ".vue", ".ts", ".mts", ".js", ".css", ".scss")
SKIP_DIRS = {"node_modules", ".git", "dist", "cache", ".temp"}

JPG_QUALITY = "90"

# A reference to an image: <path with spaces.png>, "path with spaces.png",
# 'path with spaces.png', or a path without spaces (optionally followed by ?query or #hash)
_EXT = r"\.(?:jpe?g|png|gif)"
REF_RE = re.compile(
    r"(?<=<)[^<>\n]+?" + _EXT + r"(?=>)"
    r"|(?<=\")[^\"<>\n]+?" + _EXT + r"(?=\")"
    r"|(?<=')[^'<>\n]+?" + _EXT + r"(?=')"
    r"|[^\s()'\"`<>=\[\]{},|]+?" + _EXT + r"(?=[?#)\s'\"`>\]},|]|$)",
    re.IGNORECASE)


def find_images():
    found = []
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and os.path.join(root, d) != PUBLIC]
        for f in files:
            if f.lower().endswith(CONVERT_EXT):
                found.append(os.path.join(root, f))
    return sorted(found)


def webp_path(path):
    return os.path.splitext(path)[0] + ".webp"


def convert(path):
    out = webp_path(path)
    ext = os.path.splitext(path)[1].lower()
    if ext in (".jpg", ".jpeg"):
        # Lossless when that is no bigger than the JPG (keeps every pixel),
        # otherwise high-quality lossy.
        subprocess.run(["cwebp", "-quiet", "-lossless", "-z", "6", "-metadata", "icc", path, "-o", out], check=True)
        if os.path.getsize(out) > os.path.getsize(path):
            subprocess.run(["cwebp", "-quiet", "-q", JPG_QUALITY, "-m", "6", "-sharp_yuv", "-metadata", "icc", path, "-o", out], check=True)
    elif ext == ".png":
        subprocess.run(["cwebp", "-quiet", "-lossless", "-z", "9", "-exact", "-metadata", "icc", path, "-o", out], check=True)
    else:  # .gif: gif2webp is lossless by default
        subprocess.run(["gif2webp", "-quiet", "-mt", path, "-o", out], check=True)
        if os.path.getsize(out) > os.path.getsize(path):
            subprocess.run(["gif2webp", "-quiet", "-mt", "-min_size", path, "-o", out], check=True)
        if os.path.getsize(out) > os.path.getsize(path):
            # Some screen recordings compress better as GIF: keep the GIF then.
            os.remove(out)
            return None
    return out


def candidates(token, text_file):
    """Files a reference may point to, most likely first."""
    target = urllib.parse.unquote(token.split("?", 1)[0].split("#", 1)[0])  # my%20shot.png
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith("//"):
        return []  # external URL
    if target.startswith("/"):
        return [os.path.normpath(os.path.join(PUBLIC, target.lstrip("/")))]
    paths = [os.path.normpath(os.path.join(os.path.dirname(text_file), target))]
    if not target.startswith("."):
        paths.append(os.path.normpath(os.path.join(PUBLIC, target)))  # <PublicImage src="name.png">
    return paths


def update_references(converted):
    converted = set(converted)
    changed_files = 0
    changed_refs = 0
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if not f.lower().endswith(TEXT_EXT):
                continue
            path = os.path.join(root, f)
            with open(path, encoding="utf-8", newline="") as fh:  # keep CRLF/LF as is
                text = fh.read()
            count = 0

            def repl(m):
                nonlocal count
                token = m.group(0)
                if any(c in converted for c in candidates(token, path)):
                    count += 1
                    return re.sub(r"\.(?:jpe?g|png|gif)$", ".webp", token, flags=re.IGNORECASE)
                return token

            new_text = REF_RE.sub(repl, text)
            if count:
                with open(path, "w", encoding="utf-8", newline="") as fh:
                    fh.write(new_text)
                changed_files += 1
                changed_refs += count
    return changed_files, changed_refs


def leftover_mentions(images):
    """Places that still mention an image's file name after the references were
    updated, e.g. a link written in a form this script does not recognise."""
    names = {}
    for p in images:
        base = os.path.basename(p)
        for name in {base, urllib.parse.quote(base)}:
            names.setdefault(name.lower(), []).append(p)
    if not names:
        return {}
    pattern = re.compile(r"(?<![\w.%-])(?:" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + r")(?![\w.-])",
                         re.IGNORECASE)
    found = {}
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if not f.lower().endswith(TEXT_EXT):
                continue
            path = os.path.join(root, f)
            with open(path, encoding="utf-8", newline="") as fh:
                for n, line in enumerate(fh, 1):
                    for m in pattern.finditer(line):
                        for p in names[m.group(0).lower()]:
                            found.setdefault(p, []).append(f"{os.path.relpath(path, REPO)}:{n}")
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", help="images to convert (default: all JPG/PNG/GIF in src/)")
    parser.add_argument("--keep-originals", action="store_true", help="keep the original files after converting")
    parser.add_argument("--check", action="store_true", help="only list images that still need converting; exit 1 if any")
    args = parser.parse_args()

    images = [os.path.abspath(f) for f in args.files] if args.files else find_images()
    images = [p for p in images if p.lower().endswith(CONVERT_EXT)]
    outside = [p for p in images if os.path.commonpath([p, SRC]) != SRC]
    if outside:
        sys.exit("Only images inside " + SRC + " can be converted:\n  " + "\n  ".join(outside))
    public = [p for p in images if os.path.commonpath([p, PUBLIC]) == PUBLIC]
    for p in public:
        print(f"Skipped {os.path.relpath(p, REPO)}: images in src/public/ keep their format (fixed public URLs).")
    images = [p for p in images if p not in public]

    if args.check:
        # GIFs are not reported: some stay GIF because they are smaller that way.
        todo = [p for p in images if not p.lower().endswith(".gif")]
        for p in todo:
            print(os.path.relpath(p, REPO))
        if todo:
            print(f"\n{len(todo)} image(s) should be WebP. Run: python3 scripts/convert_images_to_webp.py")
        return 1 if todo else 0

    for tool in ("cwebp", "gif2webp"):
        if not shutil.which(tool):
            sys.exit(f"'{tool}' not found. Install libwebp: 'brew install webp' (macOS) or 'sudo apt install webp' (Ubuntu).")

    clashes = [p for p in images if os.path.exists(webp_path(p))]
    if clashes:
        for p in clashes:
            print(f"error: {os.path.relpath(webp_path(p), REPO)} already exists", file=sys.stderr)
        sys.exit("Rename or remove the clashing files and run again. Nothing was converted.")

    converted = []
    kept = []
    for i, p in enumerate(images, 1):
        rel = os.path.relpath(p, REPO)
        try:
            out = convert(p)
        except subprocess.CalledProcessError:
            print(f"[{i}/{len(images)}] FAILED {rel}", file=sys.stderr)
            continue
        if out is None:
            print(f"[{i}/{len(images)}] {rel}: kept as GIF (WebP would be bigger)")
            kept.append(p)
            continue
        print(f"[{i}/{len(images)}] {rel}: {os.path.getsize(p) // 1024} KB -> {os.path.getsize(out) // 1024} KB")
        converted.append(p)

    files, refs = update_references(converted)
    print(f"\nConverted {len(converted)} of {len(images)} image(s); updated {refs} reference(s) in {files} file(s).")
    if kept:
        print(f"Kept {len(kept)} GIF(s) unchanged because WebP would be bigger.")

    ok = len(converted) + len(kept) == len(images)
    if not args.keep_originals:
        # Never delete an original that is still mentioned somewhere: its link
        # would break. Leave it for a person to fix.
        still = leftover_mentions(converted)
        for p in converted:
            if p in still:
                ok = False
                print(f"WARNING: kept {os.path.relpath(p, REPO)}: still mentioned in {', '.join(still[p])}. "
                      f"Change that link to {os.path.basename(webp_path(p))} by hand, then delete the original.",
                      file=sys.stderr)
            else:
                os.remove(p)
        print(f"Removed {len(converted) - len(still)} original file(s).")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

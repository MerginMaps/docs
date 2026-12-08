#!/usr/bin/env python3
"""
Convert JPG/PNG/GIF images in src/ to WebP and update the references to them.

  JPG/JPEG -> lossless WebP if that is no bigger than the JPG, otherwise
              lossy WebP at quality 90 (visually identical, much smaller)
  PNG      -> lossless WebP (pixel-identical, transparency kept)
  GIF      -> lossless animated WebP (frames and timing kept); a new GIF stays
              GIF if WebP would be bigger

The colour profile (ICC) is kept. Other metadata (EXIF/XMP) is dropped.
SVG and ICO files are not touched. Images in src/public/ are not converted:
they are served at fixed URLs (e.g. /docs/banner-full.png) that may be linked
from outside the docs.

A new PNG/JPG/GIF next to an existing .webp of the same name replaces it (this
is how an image is updated). Refused, with an error and nothing converted for
that file: a JPG with an EXIF rotation (WebP would show it sideways) and an
animated PNG (WebP would keep one frame). If two originals would become the
same .webp (e.g. x.png and x.jpg), nothing is converted at all.

References are updated in .md, .vue, .ts, .mts, .js, .css and .scss files under
src/. A reference is updated only when it resolves (relative to the referencing
file) to a converted file. An original is not deleted while its name still
appears anywhere in src/ in a form this script cannot read; it is kept and
reported instead. The exit code is 1 whenever something was refused, failed
or kept that way.

Requires the libwebp tools `cwebp` and `gif2webp`:
  macOS:  brew install webp
  Ubuntu: sudo apt install webp

Usage:
  python3 scripts/convert_images_to_webp.py                  # all images in src/
  python3 scripts/convert_images_to_webp.py src/field/a.png  # only these files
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

# A reference to an image: (<path with spaces.png>) in a Markdown link, "path with spaces.png",
# 'path with spaces.png', or a path without spaces (optionally followed by ?query or #hash)
_EXT = r"\.(?:jpe?g|png|gif)"
REF_RE = re.compile(
    r"(?<=\(<)[^<>\n]+?" + _EXT + r"(?=>)"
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


def text_files():
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.lower().endswith(TEXT_EXT):
                yield os.path.join(root, f)


UNREADABLE = set()  # text files that are not UTF-8: their references cannot be checked


def read_text(path):
    try:
        with open(path, encoding="utf-8", newline="") as fh:  # keep CRLF/LF as is
            return fh.read()
    except UnicodeDecodeError:
        if path not in UNREADABLE:
            UNREADABLE.add(path)
            print(f"WARNING: skipped {os.path.relpath(path, REPO)}: not a UTF-8 text file.", file=sys.stderr)
        return None


def is_animated_png(path):
    """True for an animated PNG (APNG): cwebp would keep only its first frame."""
    with open(path, "rb") as fh:
        data = fh.read()
    i = 8
    while i + 8 <= len(data):
        kind = data[i + 4:i + 8]
        if kind == b"acTL":
            return True
        if kind == b"IDAT":
            return False
        i += 12 + int.from_bytes(data[i:i + 4], "big")
    return False


def jpeg_orientation(path):
    """EXIF orientation of a JPG (1 = upright), or None if it has none."""
    try:
        with open(path, "rb") as fh:
            data = fh.read(256 * 1024)
        i = 2
        while data[:2] == b"\xff\xd8" and i + 4 <= len(data) and data[i] == 0xFF and data[i + 1] not in (0xD9, 0xDA):
            size = int.from_bytes(data[i + 2:i + 4], "big")
            if data[i + 1] == 0xE1 and data[i + 4:i + 10] == b"Exif\x00\x00":
                tiff = data[i + 10:i + 2 + size]
                order = "little" if tiff[:2] == b"II" else "big"
                ifd = int.from_bytes(tiff[4:8], order)
                for k in range(int.from_bytes(tiff[ifd:ifd + 2], order)):
                    entry = ifd + 2 + 12 * k
                    if int.from_bytes(tiff[entry:entry + 2], order) == 0x0112:
                        return int.from_bytes(tiff[entry + 8:entry + 10], order)
                return None
            i += 2 + size
    except (OSError, IndexError):
        pass
    return None


def convert(path):
    """Write the .webp for path (replacing an existing one). Returns its path,
    or None if a GIF is kept because WebP would be bigger."""
    out = webp_path(path)
    tmp = out + ".part"  # an existing .webp is only replaced once the new one is ready
    ext = os.path.splitext(path)[1].lower()
    try:
        if ext in (".jpg", ".jpeg"):
            # Lossless when that is no bigger than the JPG (keeps every pixel),
            # otherwise high-quality lossy.
            subprocess.run(["cwebp", "-quiet", "-lossless", "-z", "6", "-metadata", "icc", path, "-o", tmp], check=True)
            if os.path.getsize(tmp) > os.path.getsize(path):
                subprocess.run(["cwebp", "-quiet", "-q", JPG_QUALITY, "-m", "6", "-sharp_yuv", "-metadata", "icc", path, "-o", tmp], check=True)
        elif ext == ".png":
            subprocess.run(["cwebp", "-quiet", "-lossless", "-z", "9", "-exact", "-metadata", "icc", path, "-o", tmp], check=True)
        else:  # .gif: gif2webp is lossless by default
            subprocess.run(["gif2webp", "-quiet", "-mt", "-min_size", "-metadata", "icc", path, "-o", tmp], check=True)
            # Some screen recordings compress better as GIF: keep the GIF then,
            # unless it updates an existing .webp that pages already link to.
            if os.path.getsize(tmp) > os.path.getsize(path) and not os.path.exists(out):
                os.remove(tmp)
                return None
        os.replace(tmp, out)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    return out


def resolve(token, text_file):
    """The file a relative reference points to, or None for URLs and absolute
    paths ("/x.png" means src/public/, whose images are never converted)."""
    target = urllib.parse.unquote(token.split("?", 1)[0].split("#", 1)[0])  # my%20shot.png
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith(("/", "//")):
        return None
    return os.path.normpath(os.path.join(os.path.dirname(text_file), target))


def target_of(text, m, path):
    """The file the reference matched by m (in text of file path) points to, or None."""
    tag = text.rfind("<", 0, m.start())
    if text.startswith("<PublicImage", tag) and ">" not in text[tag:m.start()]:
        return None  # always src/public/
    return resolve(m.group(0), path)


def points_elsewhere(text, m, path, image):
    target = target_of(text, m, path)
    return target is None or (target != image and os.path.exists(target))


def update_references(converted):
    converted = set(converted)
    changed_files = 0
    changed_refs = 0
    for path in text_files():
        text = read_text(path)
        if text is None:
            continue
        count = 0

        def repl(m):
            nonlocal count
            token = m.group(0)
            if target_of(text, m, path) in converted:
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
    """Places in src/ that still mention an image's file name after the references
    were updated, e.g. a link written in a form this script cannot read, such as
    ![x](../a/image%20(1).png). Links it can read that point to another existing
    file, a URL or src/public/ do not count."""
    by_name = {}
    for p in images:
        by_name.setdefault(os.path.basename(p).lower(), []).append(p)
    if not by_name:
        return {}

    def name_re(names):
        return re.compile(r"(?<![\w.%-])(?:" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
                          + r")(?![\w.-])", re.IGNORECASE)

    any_name = name_re(by_name)
    found = {}
    for path in text_files():
        text = read_text(path)
        if text is None:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            hits = {m.group(0).lower() for t in (line, urllib.parse.unquote(line)) for m in any_name.finditer(t)}
            for name in hits:
                for p in by_name[name]:
                    rest = REF_RE.sub(lambda m: "" if points_elsewhere(line, m, path, p) else m.group(0), line)
                    if any(name_re([name]).search(t) for t in (rest, urllib.parse.unquote(rest))):
                        found.setdefault(p, []).append(f"{os.path.relpath(path, REPO)}:{n}")
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", help="images to convert (default: all JPG/PNG/GIF in src/)")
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

    # Two originals that would become the same .webp, e.g. x.png and x.jpg, or a new
    # x.png next to an x.gif that was kept as GIF: one image would be lost.
    targets = {}
    for p in images:
        stem = os.path.splitext(os.path.basename(p))[0].lower()
        folder = os.path.dirname(p)
        for f in os.listdir(folder):
            if f.lower().endswith(CONVERT_EXT) and os.path.splitext(f)[0].lower() == stem:
                targets.setdefault(webp_path(p).lower(), set()).add(os.path.join(folder, f))
    clashes = [sorted(ps) for ps in targets.values() if len(ps) > 1]
    if clashes:
        for ps in clashes:
            print(f"error: {' and '.join(os.path.relpath(p, REPO) for p in ps)} would all become "
                  f"{os.path.basename(webp_path(ps[0]))}", file=sys.stderr)
        sys.exit("Rename one of them and run again. Nothing was converted.")

    ok = True
    rotated = [p for p in images if p.lower().endswith((".jpg", ".jpeg")) and jpeg_orientation(p) not in (None, 1)]
    for p in rotated:
        ok = False
        print(f"error: {os.path.relpath(p, REPO)} is stored rotated (EXIF orientation) and would show sideways as WebP. "
              f"Rotate it in an image editor, save it again and push it again.", file=sys.stderr)
    images = [p for p in images if p not in rotated]
    animated = [p for p in images if p.lower().endswith(".png") and is_animated_png(p)]
    for p in animated:
        ok = False
        print(f"error: {os.path.relpath(p, REPO)} is an animated PNG; WebP would keep only its first frame. "
              f"Save it as GIF instead and push it again.", file=sys.stderr)
    images = [p for p in images if p not in animated]

    converted = []
    kept = []
    for i, p in enumerate(images, 1):
        rel = os.path.relpath(p, REPO)
        replaces = " (replaced the existing .webp)" if os.path.exists(webp_path(p)) else ""
        try:
            out = convert(p)
        except subprocess.CalledProcessError:
            print(f"[{i}/{len(images)}] FAILED {rel}", file=sys.stderr)
            ok = False
            continue
        if out is None:
            print(f"[{i}/{len(images)}] {rel}: kept as GIF (WebP would be bigger)")
            kept.append(p)
            continue
        print(f"[{i}/{len(images)}] {rel}: {os.path.getsize(p) // 1024} KB -> {os.path.getsize(out) // 1024} KB{replaces}")
        converted.append(p)

    files, refs = update_references(converted)
    print(f"\nConverted {len(converted)} of {len(images)} image(s); updated {refs} reference(s) in {files} file(s).")
    if kept:
        print(f"Kept {len(kept)} GIF(s) unchanged because WebP would be bigger.")

    if UNREADABLE:
        ok = False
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

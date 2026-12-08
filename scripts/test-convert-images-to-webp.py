#!/usr/bin/env python3
"""
Tests for scripts/convert_images_to_webp.py. Standard library only, plus the
libwebp tools (brew install webp / sudo apt install webp).

  python3 scripts/test-convert-images-to-webp.py -v

Each test builds a small fake docs tree in a temporary folder, copies the
script into it and runs it there, so the real repository is never touched.
"""
import base64
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import zlib

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "convert_images_to_webp.py")
HAVE_TOOLS = all(shutil.which(t) for t in ("cwebp", "gif2webp", "webpinfo"))

# Sample images: 16x16 PNG with transparency, 16x16 JPG, a 64x64 4-frame GIF, and a
# 16x16 2-frame GIF
PNG_B64 = "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAATUlEQVR4nGNgGGjAiEvijobGf2S+yo0bWNUyEtKIDtANYiJFMzY1TAwUAiZSbMemlolqLhh4A1RwxDM2gKyWiWouYCDSFehqKE7KAw8AloocFsalJlgAAAAASUVORK5CYII="
JPG_B64 = "/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAIBAQEBAQIBAQECAgICAgQDAgICAgUEBAMEBgUGBgYFBgYGBwkIBgcJBwYGCAsICQoKCgoKBggLDAsKDAkKCgr/2wBDAQICAgICAgUDAwUKBwYHCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgr/wAARCAAQABADASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD7m/4Ks/8ABVn9of8AYY/aH0b4S/CXwb4L1HTdR8F2+rzz+I9Ou5p1nku7uEqphuolCbbdCAVJyW5wQAf8Epv+CrP7Q/7c/wC0PrPwl+LXg3wXp2m6d4LuNXgn8OaddwztPHd2kIVjNdSqU23DkgKDkLzgEE/4Ks/8Epv2h/25/wBofRvi18JfGXgvTtN07wXb6RPB4j1G7hnaeO7u5iyiG1lUptuEAJYHIbjABJ/wSm/4JTftD/sMftD6z8Wvi14y8F6jpuo+C7jSIIPDmo3c06zyXdpMGYTWsShNtu4JDE5K8YJI/Zv+Nf8A/EP/APl39d9n58/Pf7r2Pgv+Mm/1m+19X5vLl5bfkf/Z"
GIF_B64 = "R0lGODlhQABAAIEAAP///x5ayNwoKAAAACH/C05FVFNDQVBFMi4wAwEAAAAh+QQACgAAACwAAAAAQABAAAAI4AAFCBxIsKDBgwgTKkwIoKHDhxAjSpxIsaLFixgzatzIsaPHjyBDihxJsqTJkygxBljJsqXLlzBjypwp8yHNlyk53nSZc+POlj01/mQZNOPQlUVVHk168WgAphIXSp1KlarNpVApOs2qFSvXiFu/gvUq1mHYsmbJcnXKtu1MtHDjyp1Lt67duySr6t2rF6/fhgf/Alh4tyrdvXL5CoCrWKBEt5AjPy3aeKDYyo65YracdXNmqJ4Xd/asmfTD0KinUjY9uvJlzGVdx27MmG/ivhMl6z7bGqHgwIKDCx9OnG5AACH5BAEKAAMALAQACQA3ADIAgf///x5ayNwoKAAAAAjYAAEIBDCgoMGDBgMoDICwocOHDwcShJhwIcWLGAdIzLiQYcaPDTdi7AiypEGRF0maLImSosqVH1tCfAmzps2bB2U+pInToU6HPHsi/NkwqNCTAzlaPOoz6cilTIc6TQk1KlKBShVa3cq1q9evYMOKHUu2rFmDAtKqFXC27ce1cOOSheuQbti1F/F+VQuSr9e0JgF3FRyYLVfDMBG7nYtT8VHHKyEvnky5smWIE21mvtwVa03PVjebFM0UNEvSpVFTNL11KkbXXIleVR36p0TanMPe3j15N+2AACH5BAEKAAMALAgACQAzAC8Agf///x5ayNwoKAAAAAjUAAEIBDCgoMGDBgMoDICwocOHBwcShJhwIcWLECViHLCQ4caPBTVi7AgSpMiLJEtuPEkxpcqLLCG6fEmzps2YD2faRIjToc6dBns2/Al0gFCERIEePZh059KKCos2fFqwqdSrWLNq3cq1a1cBYMMK8ApRrFmwZA+eXYuWrFmHb9PKvRgWZF2tbe2OzZq3ZN+ie2kGBjxY5V+bhV8mrrnY79zHkCNLTjvx5tXKNTE71VxSIFbOJic/9twZtFLSK1FnfUr1Zk+Jpj/Dnj1wNO3akmlDDAgAIfkEAQoAAwAsDAAJAC8ALACB////HlrI3CgoAAAACMwAAQgEMKCgwYMGAygMgLChw4cDCT48uJDhxIsNI2IsWHGjxwEaN3b8iDEkxpEkJ5q8iDKlw5UTW7qcSZMkzIcya4Ic6DFnzZsOfdIE2lDoTKIIjbpESnGhToRMEzp9SrWq1YkCsmoVcHXj1q9ZuzoESzas2IJfx249u/ZiW6taScaFyzWl2bN4Mdalubfm3Zl/AVPtK/gp4byIEytezPigRJ2Ph1KNfJRySoGTIVfFXNkqZ5uWf37eyLNx44ihUedFzTrq5NalGbeeGBAAOw=="
TINY_GIF_B64 = "R0lGODlhEAAQAIEAAP///wAAAAAAAAAAACH/C05FVFNDQVBFMi4wAwEAAAAh+QQAFAAAACwAAAAAEAAQAAAIHQABCBxIsKDBgwgTKlzIsKHDhxAjSpxIsaLFgQEBACH5BAEeAAIALAQABAAIAAgAgf///wAAAAAAAAAAAAgPAAMIHEiwoMGDCBMqTBgQADs="


@unittest.skipUnless(HAVE_TOOLS, "libwebp tools (cwebp, gif2webp, webpinfo) not installed")
class ConvertImagesToWebp(unittest.TestCase):
    def setUp(self):
        self.repo = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.repo, "scripts"))
        shutil.copy(SCRIPT, os.path.join(self.repo, "scripts"))
        self.addCleanup(shutil.rmtree, self.repo)

    # helpers
    def path(self, rel):
        return os.path.join(self.repo, rel)

    def image(self, rel, b64):
        os.makedirs(os.path.dirname(self.path(rel)), exist_ok=True)
        with open(self.path(rel), "wb") as fh:
            fh.write(base64.b64decode(b64))

    def text(self, rel, content=None):
        if content is None:
            with open(self.path(rel), encoding="utf-8", newline="") as fh:
                return fh.read()
        os.makedirs(os.path.dirname(self.path(rel)), exist_ok=True)
        with open(self.path(rel), "w", encoding="utf-8", newline="") as fh:
            fh.write(content)

    def run_script(self, *args):
        return subprocess.run([sys.executable, os.path.join(self.repo, "scripts", "convert_images_to_webp.py"), *args],
                              cwd=self.repo, capture_output=True, text=True)

    def run_ok(self, *args):
        r = self.run_script(*args)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r

    def stub_gif2webp(self):
        """A stand-in gif2webp that always writes an oversized file."""
        stub_dir = os.path.join(self.repo, "stub")
        os.makedirs(stub_dir)
        stub = os.path.join(stub_dir, "gif2webp")
        with open(stub, "w") as fh:
            fh.write('#!/bin/sh\nwhile [ "$1" != "-o" ]; do shift; done\nhead -c 100000 /dev/zero > "$2"\n')
        os.chmod(stub, 0o755)
        return dict(os.environ, PATH=stub_dir + os.pathsep + os.environ["PATH"])

    def webp_format(self, rel):
        return subprocess.run(["webpinfo", self.path(rel)], capture_output=True, text=True).stdout

    # conversion
    def test_png_becomes_lossless_webp_with_alpha(self):
        self.image("src/a/dot.png", PNG_B64)
        self.text("src/a/index.md", '![Dot](./dot.png "Dot")\n')
        r = self.run_script()
        self.assertEqual(r.returncode, 0, r.stderr)
        info = self.webp_format("src/a/dot.webp")
        self.assertIn("Lossless", info)
        self.assertIn("Alpha: 1", info)
        self.assertFalse(os.path.exists(self.path("src/a/dot.png")), "original should be removed")
        self.assertEqual(self.text("src/a/index.md"), '![Dot](./dot.webp "Dot")\n')

    def test_jpg_becomes_webp(self):
        self.image("src/a/box.jpg", JPG_B64)
        self.text("src/a/index.md", "![Box](./box.jpg)\n")
        r = self.run_script()
        self.assertEqual(r.returncode, 0, r.stderr)
        info = self.webp_format("src/a/box.webp")
        if "Lossless" in info:  # only chosen when it is not bigger than the JPG
            self.assertLessEqual(os.path.getsize(self.path("src/a/box.webp")), len(base64.b64decode(JPG_B64)))
        else:
            self.assertIn("Lossy", info)
        self.assertEqual(self.text("src/a/index.md"), "![Box](./box.webp)\n")

    def test_gif_becomes_lossless_animated_webp(self):
        self.image("src/a/anim.gif", GIF_B64)
        self.text("src/a/index.md", "![Anim](./anim.gif)\n")
        r = self.run_script()
        self.assertEqual(r.returncode, 0, r.stderr)
        info = self.webp_format("src/a/anim.webp")
        self.assertIn("Animation: 1", info)
        self.assertNotIn("Lossy", info)
        self.assertEqual(self.text("src/a/index.md"), "![Anim](./anim.webp)\n")
        self.assertFalse(os.path.exists(self.path("src/a/anim.gif")))

    def test_gif_stays_gif_when_webp_would_be_bigger(self):
        # Real screen recordings can compress worse as WebP; a stand-in gif2webp
        # that always writes an oversized file makes that case deterministic.
        env = self.stub_gif2webp()
        self.image("src/a/tiny.gif", TINY_GIF_B64)
        self.text("src/a/index.md", "![Tiny](./tiny.gif)\n")
        r = subprocess.run([sys.executable, os.path.join(self.repo, "scripts", "convert_images_to_webp.py")],
                           cwd=self.repo, capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("kept as GIF", r.stdout)
        self.assertTrue(os.path.exists(self.path("src/a/tiny.gif")))
        self.assertFalse(os.path.exists(self.path("src/a/tiny.webp")))
        self.assertEqual(self.text("src/a/index.md"), "![Tiny](./tiny.gif)\n")

    def test_only_given_files_are_converted(self):
        self.image("src/a/dot.png", PNG_B64)
        self.image("src/a/box.jpg", JPG_B64)
        self.run_ok(self.path("src/a/dot.png"))
        self.assertTrue(os.path.exists(self.path("src/a/dot.webp")))
        self.assertTrue(os.path.exists(self.path("src/a/box.jpg")))
        self.assertFalse(os.path.exists(self.path("src/a/box.webp")))

    def test_new_image_replaces_existing_webp(self):
        # how an image is updated: upload a new PNG/JPG with the same name
        os.makedirs(self.path("src/a"))
        with open(self.path("src/a/dot.webp"), "wb") as fh:
            fh.write(b"old")
        self.image("src/a/dot.png", PNG_B64)
        self.text("src/a/index.md", "![Dot](./dot.webp)\n")
        r = self.run_ok()
        self.assertIn("replaced the existing .webp", r.stdout)
        self.assertIn("Lossless", self.webp_format("src/a/dot.webp"))
        self.assertFalse(os.path.exists(self.path("src/a/dot.png")))
        self.assertFalse(os.path.exists(self.path("src/a/dot.webp.part")))
        self.assertEqual(self.text("src/a/index.md"), "![Dot](./dot.webp)\n")

    def test_updated_gif_replaces_webp_even_if_bigger(self):
        # pages already link to the .webp, so it must be updated, not left stale
        env = self.stub_gif2webp()
        self.image("src/a/anim.webp", PNG_B64)
        self.image("src/a/anim.gif", TINY_GIF_B64)
        r = subprocess.run([sys.executable, os.path.join(self.repo, "scripts", "convert_images_to_webp.py")],
                           cwd=self.repo, capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(os.path.getsize(self.path("src/a/anim.webp")), 100000)
        self.assertFalse(os.path.exists(self.path("src/a/anim.gif")))

    def test_same_name_different_type_stops_everything(self):
        self.image("src/a/x.png", PNG_B64)
        self.image("src/a/x.jpg", JPG_B64)
        self.text("src/a/index.md", "![A](./x.png)\n![B](./x.jpg)\n")
        r = self.run_script()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("would all become x.webp", r.stderr)
        self.assertFalse(os.path.exists(self.path("src/a/x.webp")))
        self.assertTrue(os.path.exists(self.path("src/a/x.png")) and os.path.exists(self.path("src/a/x.jpg")))
        self.assertEqual(self.text("src/a/index.md"), "![A](./x.png)\n![B](./x.jpg)\n")

    def test_rotated_jpg_is_refused(self):
        # A JPG with EXIF orientation 6 (phone photo held upright): cwebp ignores it
        tiff = (b"MM\x00\x2a\x00\x00\x00\x08" + b"\x00\x01"
                + b"\x01\x12\x00\x03\x00\x00\x00\x01\x00\x06\x00\x00" + b"\x00\x00\x00\x00")
        payload = b"Exif\x00\x00" + tiff
        jpg = base64.b64decode(JPG_B64)
        rotated = jpg[:2] + b"\xff\xe1" + (len(payload) + 2).to_bytes(2, "big") + payload + jpg[2:]
        os.makedirs(self.path("src/a"))
        with open(self.path("src/a/photo.jpg"), "wb") as fh:
            fh.write(rotated)
        self.image("src/a/box.jpg", JPG_B64)
        r = self.run_script()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("src/a/photo.jpg is stored rotated", r.stderr)
        self.assertTrue(os.path.exists(self.path("src/a/photo.jpg")))
        self.assertFalse(os.path.exists(self.path("src/a/photo.webp")))
        self.assertTrue(os.path.exists(self.path("src/a/box.webp")), "other images are still converted")

    # references
    def test_reference_from_another_folder(self):
        self.image("src/a/dot.png", PNG_B64)
        self.text("src/b/c/index.md", '![Dot](../../a/dot.png "Dot")\n')
        self.run_ok()
        self.assertEqual(self.text("src/b/c/index.md"), '![Dot](../../a/dot.webp "Dot")\n')

    def test_public_images_are_not_converted(self):
        # src/public/ files have fixed URLs that may be linked from outside the docs
        self.image("src/public/logo.png", PNG_B64)
        page = '<PublicImage src="logo.png" title="Logo" />\n'
        self.text("src/a/index.md", page)
        r = self.run_script()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(os.path.exists(self.path("src/public/logo.png")))
        self.assertFalse(os.path.exists(self.path("src/public/logo.webp")))
        self.assertEqual(self.text("src/a/index.md"), page)
        r = self.run_script(self.path("src/public/logo.png"))  # also when given explicitly
        self.assertIn("Skipped src/public/logo.png", r.stdout)
        self.assertFalse(os.path.exists(self.path("src/public/logo.webp")))
        self.assertEqual(self.run_script("--check").returncode, 0)

    def test_text_that_is_not_a_link_to_a_converted_file_is_unchanged(self):
        self.image("src/a/photo.jpg", JPG_B64)
        page = ("![Photo](./photo.jpg)\n"
                "![Other](./my-photo.jpg)\n"                     # similar name, file does not exist
                "The app saves photos as `image.jpg`.\n"         # prose example
                "The file extension (`.jpg`) is added.\n"
                "![Remote](https://example.com/photo.jpg)\n")    # external URL
        self.text("src/a/index.md", page)
        self.run_ok()
        self.assertEqual(self.text("src/a/index.md"), page.replace("(./photo.jpg)", "(./photo.webp)"))

    def test_same_name_in_another_folder_is_not_confused(self):
        self.image("src/a/photo.jpg", JPG_B64)
        self.image("src/b/photo.jpg", JPG_B64)
        self.text("src/a/index.md", "![A](./photo.jpg)\n![B](../b/photo.jpg)\n")
        self.run_ok(self.path("src/a/photo.jpg"))
        self.assertEqual(self.text("src/a/index.md"), "![A](./photo.webp)\n![B](../b/photo.jpg)\n")

    def test_file_names_with_spaces(self):
        # e.g. macOS screenshots: "Screenshot 2026-12-08 at 10.32.11.png"
        self.image("src/a/Screenshot 2026-12-08 at 10.32.11.png", PNG_B64)
        self.image("src/a/my shot.png", PNG_B64)
        self.image("src/a/other shot.png", PNG_B64)
        self.text("src/a/index.md", '![A](<./Screenshot 2026-12-08 at 10.32.11.png> "A")\n'
                                    '![B](./my%20shot.png)\n'
                                    '<img src="other shot.png">\n')
        r = self.run_script()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.text("src/a/index.md"), '![A](<./Screenshot 2026-12-08 at 10.32.11.webp> "A")\n'
                                                      '![B](./my%20shot.webp)\n'
                                                      '<img src="other shot.webp">\n')
        self.assertTrue(os.path.exists(self.path("src/a/Screenshot 2026-12-08 at 10.32.11.webp")))

    def test_original_kept_if_a_link_could_not_be_updated(self):
        self.image("src/a/my shot.png", PNG_B64)
        self.text("src/a/index.md", "![Bad](./my shot.png)\n")  # spaces without <...>: not recognised
        r = self.run_script()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("WARNING: kept src/a/my shot.png", r.stderr)
        self.assertIn("src/a/index.md:1", r.stderr)
        self.assertTrue(os.path.exists(self.path("src/a/my shot.png")), "original must not be deleted")

    def test_public_image_with_same_named_file_in_page_folder(self):
        self.image("src/public/logo.png", PNG_B64)
        self.image("src/a/logo.png", PNG_B64)
        self.text("src/a/index.md", '<PublicImage src="logo.png" title="L" />\n![Local](./logo.png)\n')
        self.run_ok()
        self.assertEqual(self.text("src/a/index.md"), '<PublicImage src="logo.png" title="L" />\n![Local](./logo.webp)\n')
        self.assertTrue(os.path.exists(self.path("src/public/logo.png")))
        self.assertFalse(os.path.exists(self.path("src/a/logo.png")))

    def test_link_with_parentheses_does_not_break(self):
        # e.g. "image (1).png" from a browser download, linked with %20
        self.image("src/a/image (1).png", PNG_B64)
        self.text("src/a/index.md", "![P](./image%20(1).png)\n")
        r = self.run_script()
        if r.returncode == 0:  # link understood and updated
            self.assertEqual(self.text("src/a/index.md"), "![P](./image%20(1).webp)\n")
        else:  # link not understood: the original must stay so the page still works
            self.assertIn("WARNING: kept src/a/image (1).png", r.stderr)
            self.assertTrue(os.path.exists(self.path("src/a/image (1).png")))

    def test_uppercase_extension_and_css(self):
        self.image("src/a/Dot.PNG", PNG_B64)
        self.text("src/a/index.md", "![Dot](./Dot.PNG)\n")
        self.text("src/a/style.css", ".x { background: url(./Dot.PNG); }\n")
        self.run_ok()
        self.assertTrue(os.path.exists(self.path("src/a/Dot.webp")))
        self.assertEqual(self.text("src/a/index.md"), "![Dot](./Dot.webp)\n")
        self.assertEqual(self.text("src/a/style.css"), ".x { background: url(./Dot.webp); }\n")

    def test_unreadable_link_in_another_folder_keeps_original(self):
        self.image("src/a/image (1).png", PNG_B64)
        self.text("src/b/index.md", "![P](../a/image%20(1).png)\n")  # parentheses: not understood
        r = self.run_script()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("WARNING: kept src/a/image (1).png", r.stderr)
        self.assertIn("src/b/index.md:1", r.stderr)
        self.assertTrue(os.path.exists(self.path("src/a/image (1).png")), "the page must not break")

    def test_unquoted_html_attributes(self):
        self.image("src/a/dot.png", PNG_B64)
        self.text("src/a/index.md", "<img alt=x src=./dot.png>\n")
        self.text("src/b/index.md", "<img alt=y src=../a/dot.png>\n")
        self.run_ok()
        self.assertEqual(self.text("src/a/index.md"), "<img alt=x src=./dot.webp>\n")
        self.assertEqual(self.text("src/b/index.md"), "<img alt=y src=../a/dot.webp>\n")

    def test_new_image_next_to_original_with_same_name_stops_everything(self):
        # e.g. a GIF kept as GIF, and a new PNG with the same name: one would be lost
        self.image("src/a/x.gif", GIF_B64)
        self.image("src/a/x.png", PNG_B64)
        self.text("src/a/index.md", "![A](./x.gif)\n![B](./x.png)\n")
        r = self.run_script(self.path("src/a/x.png"))  # only the new file, as in the workflow
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("would all become x.webp", r.stderr)
        self.assertFalse(os.path.exists(self.path("src/a/x.webp")))
        self.assertEqual(self.text("src/a/index.md"), "![A](./x.gif)\n![B](./x.png)\n")

    def test_animated_png_is_refused(self):
        png = base64.b64decode(PNG_B64)
        actl = b"acTL" + (2).to_bytes(4, "big") + (0).to_bytes(4, "big")
        chunk = (8).to_bytes(4, "big") + actl + zlib.crc32(actl).to_bytes(4, "big")
        apng = png[:33] + chunk + png[33:]  # right after the IHDR chunk
        os.makedirs(self.path("src/a"))
        with open(self.path("src/a/anim.png"), "wb") as fh:
            fh.write(apng)
        self.image("src/a/dot.png", PNG_B64)
        r = self.run_script()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("src/a/anim.png is an animated PNG", r.stderr)
        self.assertTrue(os.path.exists(self.path("src/a/anim.png")))
        self.assertFalse(os.path.exists(self.path("src/a/anim.webp")))
        self.assertTrue(os.path.exists(self.path("src/a/dot.webp")), "other images are still converted")

    def test_gif_keeps_colour_profile(self):
        # a stand-in gif2webp that records its arguments
        stub_dir = os.path.join(self.repo, "stub")
        os.makedirs(stub_dir)
        log = os.path.join(self.repo, "args.txt")
        with open(os.path.join(stub_dir, "gif2webp"), "w") as fh:
            fh.write(f'#!/bin/sh\necho "$@" >> "{log}"\nwhile [ "$1" != "-o" ]; do shift; done\nprintf x > "$2"\n')
        os.chmod(os.path.join(stub_dir, "gif2webp"), 0o755)
        self.image("src/a/anim.gif", GIF_B64)
        env = dict(os.environ, PATH=stub_dir + os.pathsep + os.environ["PATH"])
        r = subprocess.run([sys.executable, os.path.join(self.repo, "scripts", "convert_images_to_webp.py")],
                           cwd=self.repo, capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(log) as fh:
            calls = fh.read().splitlines()
        self.assertTrue(calls and all("-metadata icc" in c for c in calls), calls)

    def test_non_utf8_text_file_fails_cleanly(self):
        self.image("src/a/dot.png", PNG_B64)
        self.text("src/a/index.md", "![Dot](./dot.png)\n")
        with open(self.path("src/a/clip.ts"), "wb") as fh:  # e.g. an MPEG-TS video
            fh.write(b"\x47\xff\xfe\x00")
        r = self.run_script()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("WARNING: skipped src/a/clip.ts: not a UTF-8 text file", r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(self.text("src/a/index.md"), "![Dot](./dot.webp)\n")

    def test_line_endings_are_kept(self):
        self.image("src/a/dot.png", PNG_B64)
        self.text("src/a/index.md", "Intro\r\n![Dot](./dot.png)\r\nEnd\r\n")
        self.text("src/a/unix.md", "Intro\n![Dot](./dot.png)\n")
        self.run_ok()
        self.assertEqual(self.text("src/a/index.md"), "Intro\r\n![Dot](./dot.webp)\r\nEnd\r\n")
        self.assertEqual(self.text("src/a/unix.md"), "Intro\n![Dot](./dot.webp)\n")

    def test_query_and_anchor_suffix(self):
        self.image("src/a/dot.png", PNG_B64)
        self.text("src/a/index.md", "![Dot](./dot.png#center)\n")
        self.run_ok()
        self.assertEqual(self.text("src/a/index.md"), "![Dot](./dot.webp#center)\n")

    def test_svg_and_ico_untouched(self):
        self.text("src/a/icon.svg", "<svg xmlns='http://www.w3.org/2000/svg'/>")
        self.image("src/a/favicon.ico", PNG_B64)
        self.run_ok()
        self.assertTrue(os.path.exists(self.path("src/a/icon.svg")))
        self.assertTrue(os.path.exists(self.path("src/a/favicon.ico")))
        self.assertFalse(os.path.exists(self.path("src/a/favicon.webp")))

    # --check (used by CI)
    def test_check_fails_on_png_or_jpg_and_changes_nothing(self):
        self.image("src/a/dot.png", PNG_B64)
        r = self.run_script("--check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("src/a/dot.png", r.stdout)
        self.assertFalse(os.path.exists(self.path("src/a/dot.webp")))

    def test_check_passes_with_only_webp_svg_and_gif(self):
        self.image("src/a/anim.gif", GIF_B64)
        self.text("src/a/icon.svg", "<svg/>")
        self.image("src/a/dot.webp", PNG_B64)
        self.assertEqual(self.run_script("--check").returncode, 0)


if __name__ == "__main__":
    unittest.main()

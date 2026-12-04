#!/usr/bin/env python3
"""Generate the launcher update manifest for the current release tag."""
import argparse
import hashlib
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ASSET = "hearthborn-launcher.jar"


def package(launcher, tag):
    if launcher.name != ASSET or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", tag) or ".." in tag:
        raise ValueError("Invalid launcher asset or release tag")
    version = (ROOT / "launcher/VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d{1,4}(?:\.\d{1,4}){1,3}", version):
        raise ValueError("Invalid launcher version")
    with zipfile.ZipFile(launcher) as jar:
        properties = dict(line.split("=", 1) for line in jar.read("launcher.properties").decode().splitlines())
        if properties.get("version") != version or properties.get("repository") != "Jagy2014/HafenGo":
            raise ValueError("Launcher must match the release version and public repository")
        if "hearthborn/launcher/Launcher.class" not in jar.namelist() or jar.testzip() is not None:
            raise ValueError("Invalid launcher JAR")
    data = launcher.read_bytes()
    if len(data) > 16 * 1024 * 1024:
        raise ValueError("Launcher update exceeds the client size limit")
    output = launcher.with_name("hearthborn-launcher-update.properties")
    output.write_text(f"format=1\nversion={version}\ntag={tag}\nasset={ASSET}\n"
                      f"size={len(data)}\nsha256={hashlib.sha256(data).hexdigest()}\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("launcher", type=Path)
    parser.add_argument("tag")
    args = parser.parse_args()
    package(args.launcher, args.tag)

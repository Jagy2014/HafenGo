#!/usr/bin/env python3
"""Verify the locally packaged client attached to a draft release."""
import hashlib
from pathlib import Path
import sys
import zipfile

from package_release import JARS, NATIVE, ROOT, TOKEN


def verify(directory, tag):
    manifest = dict(line.split("=", 1) for line in
                    (directory / "hearthborn-release.properties").read_text(encoding="utf-8").splitlines())
    version = manifest["version"]
    if not TOKEN.fullmatch(version) or ".." in version or manifest["tag"] != tag or tag != f"v{version}":
        raise ValueError("The tag and client manifest version do not match")
    if manifest["format"] != "1" or manifest["java.major"] != "22" or manifest["launcher.min"] != "1":
        raise ValueError("Unsupported archive or Java version")
    if manifest["launcher.latest"] != (ROOT / "launcher/VERSION").read_text().strip():
        raise ValueError("The manifest and workflow checkout use different launcher versions")
    archive = directory / "hearthborn-client.zip"
    if manifest["asset"] != archive.name or archive.stat().st_size != int(manifest["size"]):
        raise ValueError("Unexpected client archive name or size")
    digest = hashlib.sha256()
    with archive.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != manifest["sha256"]:
        raise ValueError("The client archive SHA-256 does not match the manifest")
    required = set(JARS) | {"COPYING", "RELEASE.txt", "haven-config.properties"}
    with zipfile.ZipFile(archive) as packed:
        names = packed.namelist()
        if len(set(names)) != len(names) or not required <= set(names):
            raise ValueError("The client archive has missing or duplicate entries")
        if any(name not in required and not NATIVE.fullmatch(name) for name in names):
            raise ValueError("The client archive contains a file outside the release allowlist")
        if packed.testzip() is not None:
            raise ValueError("The client archive failed its ZIP integrity check")
    print(f"Verified the client archive for {tag}")


if __name__ == "__main__":
    verify(Path(sys.argv[1]), sys.argv[2])

#!/usr/bin/env python3
"""Create the public client archive and its update manifest from an explicit allowlist."""
import argparse
import hashlib
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
JARS = ('hafen.jar', 'hafen-panama.jar', 'hafen-res.jar', 'builtin-res.jar',
        'jogl-all.jar', 'gluegen-rt.jar', 'lwjgl-fat.jar', 'lwjgl-awt.jar',
        'lwjgl-opengl-fat.jar', 'steamworks4j.jar', 'sqlite-jdbc.jar')
NATIVE = re.compile(r'(?:jogl-all|gluegen-rt|steamworks4j)-natives-[a-z0-9-]+\.jar')
TOKEN = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,79}')
CONFIG = '''haven.server=game.havenandhearth.com
haven.cachebase=http://game.havenandhearth.com/render/
haven.mapbase=http://game.havenandhearth.com/java/
haven.resurl=https://game.havenandhearth.com/res/
haven.screenurl=https://game.havenandhearth.com/mt/ss
haven.dynresurl=https://game.havenandhearth.com/mt/dynres/
haven.srvmon=https://game.havenandhearth.com/mt/srv-mon
haven.newsfeed=https://www.havenandhearth.com/forum/feed.php?mode=news
'''


def package(source, destination, version, tag):
    for token in (version, tag):
        if not TOKEN.fullmatch(token) or '..' in token:
            raise ValueError('Use a release version/tag containing letters, digits, dots and hyphens')
    for name in JARS:
        if not (source / name).is_file(): raise FileNotFoundError(source / name)
    with zipfile.ZipFile(source / 'hafen.jar') as jar:
        raw = jar.read('META-INF/MANIFEST.MF').decode('utf-8').replace('\r\n ', '').replace('\n ', '')
        manifest = dict(line.split(': ', 1) for line in raw.splitlines() if ': ' in line)
        if manifest.get('Main-Class') != 'haven.Client': raise ValueError('Unexpected client main class')
        for dependency in manifest.get('Class-Path', '').split():
            if dependency not in JARS: raise ValueError(f'Unlisted dependency: {dependency}')
        class_version = int.from_bytes(jar.read('haven/Client.class')[6:8], 'big')
        if class_version > 66: raise ValueError('Client requires a newer Java than the bundled Java 22')
    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / 'hearthborn-client.zip'
    manifest_path = destination / 'hearthborn-release.properties'
    if archive.exists() or manifest_path.exists():
        raise FileExistsError('Release output already exists; use a new output directory for each release')
    temporary = archive.with_suffix('.zip.tmp')
    try:
        with zipfile.ZipFile(temporary, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as release:
            for name in JARS: release.write(source / name, name)
            for path in sorted(source.iterdir()):
                if path.is_file() and NATIVE.fullmatch(path.name): release.write(path, path.name)
            release.writestr('haven-config.properties', CONFIG)
            release.write(ROOT / 'COPYING', 'COPYING')
            release.writestr('RELEASE.txt', f'HafenGo {version}\nJava runtime supplied by HafenGo Launcher.\n')
        temporary.replace(archive)
    finally:
        temporary.unlink(missing_ok=True)
    digest_state = hashlib.sha256()
    with archive.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest_state.update(block)
    digest = digest_state.hexdigest()
    launcher = (ROOT / 'launcher/VERSION').read_text(encoding='utf-8').strip()
    manifest_path.write_text(f'format=1\nversion={version}\ntag={tag}\nasset={archive.name}\n'
                             f'sha256={digest}\nsize={archive.stat().st_size}\njava.major=22\nlauncher.min=1\nlauncher.latest={launcher}\n', encoding='utf-8')
    print(archive)
    print(manifest_path)
    return archive, manifest_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', required=True)
    parser.add_argument('--tag', help='GitHub Release tag; defaults to vVERSION')
    parser.add_argument('--bin', type=Path, default=ROOT / 'bin')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    package(args.bin.resolve(), args.output.resolve(), args.version, args.tag or 'v' + args.version)


if __name__ == '__main__': main()

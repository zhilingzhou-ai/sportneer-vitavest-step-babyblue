#!/usr/bin/env python3
"""Install the bundled skill and desktop pet using Python's standard library."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import struct
import sys

SLUG = 'sportneer-vitavest-step-babyblue'
NAME = 'Sportneer VitaVest Step Babyblue'
ROOT = Path(__file__).resolve().parents[1]
ENTRIES = ('SKILL.md', 'README.md', 'agents', 'scripts', 'assets')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_source():
    assets = ROOT / 'assets'
    checks = json.loads((assets / 'checksums.json').read_text(encoding='utf-8'))
    for name in ('pet.json', 'spritesheet.png'):
        if digest(assets / name) != checks[name]:
            raise ValueError('Bundled asset checksum mismatch: ' + name)
    manifest = json.loads((assets / 'pet.json').read_text(encoding='utf-8'))
    expected = {'id': SLUG, 'displayName': NAME, 'spriteVersionNumber': 2,
                'spritesheetPath': 'spritesheet.png'}
    if any(manifest.get(k) != v for k, v in expected.items()):
        raise ValueError('Bundled pet manifest does not match this package')
    raw = (assets / 'spritesheet.png').read_bytes()
    if not (26 <= len(raw) <= 20 * 1024 * 1024):
        raise ValueError('Invalid sprite file size')
    if raw[:8] != b'\x89PNG\r\n\x1a\n' or raw[12:16] != b'IHDR':
        raise ValueError('Sprite is not a PNG')
    if struct.unpack('>IIBB', raw[16:26]) != (1536, 2288, 8, 6):
        raise ValueError('Expected a 1536x2288 8-bit RGBA sprite sheet')


def package_files():
    result = {}
    for entry in ENTRIES:
        path = ROOT / entry
        files = [path] if path.is_file() else sorted(path.rglob('*'))
        for file in files:
            if file.is_file() and '__pycache__' not in file.parts and file.suffix != '.pyc':
                if file.is_symlink():
                    raise ValueError('Package symlinks are not supported')
                result[file.relative_to(ROOT)] = file
    return result


def compare(destination, files, verify):
    missing = []
    if destination.is_symlink():
        raise ValueError('Refusing symlink destination: ' + str(destination))
    for relative, source in files.items():
        target = destination / relative
        if target.is_symlink() or any(p.is_symlink() for p in target.parents):
            raise ValueError('Refusing symlink path: ' + str(target))
        if target.exists():
            if not target.is_file() or digest(target) != digest(source):
                raise ValueError('Existing file differs; no files changed: ' + str(target))
        else:
            missing.append((source, target))
    if verify and missing:
        raise ValueError('Missing installed file: ' + str(missing[0][1]))
    return missing


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--codex-home', type=Path, help='Defaults to CODEX_HOME or ~/.codex')
    parser.add_argument('--verify', action='store_true', help='Read-only installation verification')
    args = parser.parse_args(argv)
    validate_source()
    home = (args.codex_home or Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex')).expanduser().resolve()
    pet = home / 'pets' / SLUG
    skill = home / 'skills' / SLUG
    pet_files = {Path(n): ROOT / 'assets' / n for n in ('pet.json', 'spritesheet.png')}
    pending = compare(pet, pet_files, args.verify)
    pending += compare(skill, package_files(), args.verify)
    if not args.verify:
        for source, target in pending:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as stream:
                stream.write(source.read_bytes())
        compare(pet, pet_files, True)
        compare(skill, package_files(), True)
    print(json.dumps({'ok': True, 'operation': 'verify' if args.verify else 'install',
                      'name': NAME, 'pet_directory': str(pet), 'skill_directory': str(skill),
                      'files_created': 0 if args.verify else len(pending),
                      'desktop_visibility': 'not changed; select the pet and use Show pet'}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, struct.error) as exc:
        print('Installation failed: ' + str(exc), file=sys.stderr)
        sys.exit(1)

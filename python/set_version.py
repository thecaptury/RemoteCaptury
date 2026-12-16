#!/usr/bin/env python3
"""Stamp the package version into remotecaptury/__init__.py from a git tag.

Usage: set_version.py <tag>        e.g. set_version.py v1.1.1

setup.py / pyproject.toml read __version__ from that file, so running this
before the build makes the release tag the single source of truth.
"""
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit(__doc__)

match = re.fullmatch(r'v?(\d+\.\d+\.\d+(?:(?:a|b|rc)\d+|\.post\d+|\.dev\d+)?)', sys.argv[1])
if match is None:
    sys.exit("'%s' is not a version tag like v1.2.3" % sys.argv[1])
version = match.group(1)

path = Path(__file__).resolve().parent / 'remotecaptury' / '__init__.py'
text = path.read_text(encoding='utf-8')
text, count = re.subn(r'^__version__\s*=\s*["\'][^"\']*["\']', "__version__ = '%s'" % version, text, flags=re.MULTILINE)
if count != 1:
    sys.exit('could not find __version__ in %s' % path)
path.write_text(text, encoding='utf-8')
print('version set to', version)

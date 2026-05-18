#!/usr/bin/env python3
import json
import os
from pathlib import Path

def gather_context():
    root = Path(__file__).resolve().parent
    readme = (root.parent / 'README.md')
    files = {}
    if readme.exists():
        files['README.md'] = readme.read_text(encoding='utf-8')
    # include a couple of source files for demo
    for p in ['app.py', 'static/index.html']:
        fp = root.parent / p
        if fp.exists():
            files[p] = fp.read_text(encoding='utf-8')
    return {
        'repo': root.parent.name,
        'mcp_demo': True,
        'files': files,
        'env_preview': {k: os.environ.get(k) for k in ['GITHUB_REPOSITORY', 'GITHUB_ACTOR']}
    }

def main():
    ctx = gather_context()
    print(json.dumps(ctx, indent=2))

if __name__ == '__main__':
    main()

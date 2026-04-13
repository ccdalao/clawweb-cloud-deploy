#!/usr/bin/env python3
import argparse
import ftplib
import json
import os
from pathlib import Path

EXCLUDES = {
    '.git', '.github', '.idea', '.vscode', 'node_modules', '__pycache__', '.DS_Store'
}


def should_skip(path: Path) -> bool:
    for part in path.parts:
        if part in EXCLUDES:
            return True
    return False


def ensure_remote_dir(ftp: ftplib.FTP, remote_dir: str):
    parts = [p for p in remote_dir.replace('\\', '/').split('/') if p]
    if not parts:
        return
    current = ''
    for part in parts:
        current += '/' + part
        try:
            ftp.mkd(current)
        except Exception:
            pass


def upload_dir(ftp: ftplib.FTP, local_dir: Path, remote_dir: str):
    uploaded = []
    ensure_remote_dir(ftp, remote_dir)
    for root, dirs, files in os.walk(local_dir):
        root_path = Path(root)
        dirs[:] = [d for d in dirs if d not in EXCLUDES]
        rel = root_path.relative_to(local_dir)
        remote_current = remote_dir.rstrip('/')
        if str(rel) != '.':
            remote_current = remote_current + '/' + str(rel).replace('\\', '/')
            ensure_remote_dir(ftp, remote_current)
        for name in files:
            local_file = root_path / name
            if should_skip(local_file):
                continue
            remote_file = remote_current.rstrip('/') + '/' + name
            with local_file.open('rb') as f:
                ftp.storbinary(f'STOR {remote_file}', f)
            uploaded.append({
                'local': str(local_file),
                'remote': remote_file,
                'size': local_file.stat().st_size,
            })
    return uploaded


def main():
    parser = argparse.ArgumentParser(description='Upload current project directory to ClawWeb FTP wwwroot.')
    parser.add_argument('--host', required=True)
    parser.add_argument('--port', type=int, default=21)
    parser.add_argument('--username', required=True)
    parser.add_argument('--password', required=True)
    parser.add_argument('--local-dir', default='.')
    parser.add_argument('--remote-dir', default='/wwwroot')
    parser.add_argument('--timeout', type=int, default=30)
    parser.add_argument('--passive', action='store_true')
    parser.add_argument('--output-json', default='')
    args = parser.parse_args()

    local_dir = Path(args.local_dir).resolve()
    if not local_dir.exists() or not local_dir.is_dir():
        raise SystemExit(f'local directory not found: {local_dir}')

    ftp = ftplib.FTP()
    ftp.connect(args.host, args.port, timeout=args.timeout)
    ftp.login(args.username, args.password)
    ftp.set_pasv(args.passive)

    try:
        uploaded = upload_dir(ftp, local_dir, args.remote_dir)
    finally:
        try:
            ftp.quit()
        except Exception:
            pass

    result = {
        'ok': True,
        'host': args.host,
        'port': args.port,
        'username': args.username,
        'local_dir': str(local_dir),
        'remote_dir': args.remote_dir,
        'uploaded_count': len(uploaded),
        'uploaded': uploaded,
        'entry_candidates': ['index.html', 'index.php']
    }

    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output_json:
        Path(args.output_json).write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()

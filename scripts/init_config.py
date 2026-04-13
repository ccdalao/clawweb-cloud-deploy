#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

DEFAULT_CONFIG = {
    'version': 1,
    'provider': 'clawweb',
    'sd_key': '',
    'site_url': '',
    'ftp': {
        'host': '',
        'port': 21,
        'username': '',
        'password': '',
        'remote_dir': '/wwwroot'
    },
    'runtime': {
        'homepage': 'index.php',
        'backend': 'php7.0',
        'database': 'mysql'
    },
    'host_status': '',
    'product_name': '',
    'expired_at': '',
    'last_sync_at': ''
}


def main():
    parser = argparse.ArgumentParser(description='Initialize clawweb deploy config in project root.')
    parser.add_argument('--project-dir', default='.')
    parser.add_argument('--filename', default='clawweb-deploy.json')
    parser.add_argument('--force', action='store_true')
    args = parser.parse_args()

    project_dir = Path(args.project_dir).resolve()
    project_dir.mkdir(parents=True, exist_ok=True)
    config_path = project_dir / args.filename

    if config_path.exists() and not args.force:
        print(json.dumps({
            'ok': True,
            'message': 'config_already_exists',
            'config_path': str(config_path)
        }, ensure_ascii=False, indent=2))
        return

    config_path.write_text(json.dumps(DEFAULT_CONFIG, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({
        'ok': True,
        'message': 'config_initialized',
        'config_path': str(config_path)
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

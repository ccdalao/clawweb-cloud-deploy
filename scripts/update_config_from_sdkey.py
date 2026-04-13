#!/usr/bin/env python3
import argparse
import json
from datetime import datetime
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description='Update clawweb deploy config from sd-key query result.')
    parser.add_argument('--config', required=True)
    parser.add_argument('--query-result', required=True)
    args = parser.parse_args()

    config_path = Path(args.config).resolve()
    query_path = Path(args.query_result).resolve()

    config = json.loads(config_path.read_text(encoding='utf-8'))
    query = json.loads(query_path.read_text(encoding='utf-8'))

    data = query.get('normalized', {}) if query.get('ok') else {}

    if not query.get('ok'):
        print(json.dumps({
            'ok': False,
            'message': query.get('message', 'query_failed')
        }, ensure_ascii=False, indent=2))
        raise SystemExit(1)

    config['site_url'] = data.get('site_url', '')
    config['ftp']['host'] = data.get('ftp_host', '')
    config['ftp']['port'] = data.get('ftp_port', 21)
    config['ftp']['username'] = data.get('ftp_username', '')
    config['ftp']['password'] = data.get('ftp_password', '')
    config['ftp']['remote_dir'] = data.get('remote_dir', '/wwwroot')
    config['host_status'] = data.get('status', '')
    config['product_name'] = data.get('product_name', '')
    config['expired_at'] = data.get('expired_at', '')
    config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding='utf-8')

    print(json.dumps({
        'ok': True,
        'message': 'config_updated',
        'config_path': str(config_path),
        'site_url': config.get('site_url', ''),
        'host_status': config.get('host_status', '')
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

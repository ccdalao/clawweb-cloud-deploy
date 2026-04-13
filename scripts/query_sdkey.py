#!/usr/bin/env python3
import argparse
import json
import sys
import urllib.parse
import urllib.request


def fetch_json(url: str, timeout: int):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'clawweb-simple-deploy/1.0'
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        status = resp.getcode()
        body = resp.read().decode('utf-8', errors='replace')
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            return {
                'ok': False,
                'http_status': status,
                'message': 'invalid_json_response',
                'raw': body,
            }
        return {
            'ok': True,
            'http_status': status,
            'response': data,
        }


def main():
    parser = argparse.ArgumentParser(description='Query ClawWeb sd-key API and normalize result.')
    parser.add_argument('--sd-key', required=True)
    parser.add_argument('--base-url', default='http://idc.open.clawweb.top')
    parser.add_argument('--timeout', type=int, default=20)
    args = parser.parse_args()

    sd_key = (args.sd_key or '').strip()
    if not sd_key:
        print(json.dumps({
            'ok': False,
            'message': 'missing_sd_key'
        }, ensure_ascii=False))
        sys.exit(1)

    url = args.base_url.rstrip('/') + '/sdkey_json.php?sd_key=' + urllib.parse.quote(sd_key)

    try:
        result = fetch_json(url, args.timeout)
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', errors='replace') if hasattr(e, 'read') else ''
        try:
            parsed = json.loads(body) if body else {}
        except json.JSONDecodeError:
            parsed = {}
        print(json.dumps({
            'ok': False,
            'http_status': e.code,
            'query_url': url,
            'response': parsed,
            'message': parsed.get('message', 'http_error') if isinstance(parsed, dict) else 'http_error'
        }, ensure_ascii=False, indent=2))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({
            'ok': False,
            'message': 'request_failed',
            'error': str(e),
            'query_url': url,
        }, ensure_ascii=False, indent=2))
        sys.exit(1)

    response = result.get('response', {})
    payload = {
        'ok': bool(response.get('ok')),
        'http_status': result.get('http_status', 200),
        'query_url': url,
        'message': response.get('message', ''),
        'data': response.get('data', {}) if isinstance(response, dict) else {},
    }

    if payload['ok']:
        data = payload['data']
        payload['normalized'] = {
            'site_url': data.get('default_domain', ''),
            'ftp_host': data.get('ftp_host', ''),
            'ftp_port': data.get('ftp_port', 21),
            'ftp_username': data.get('ftp_username', ''),
            'ftp_password': data.get('ftp_password', ''),
            'status': data.get('status', ''),
            'product_name': data.get('product_name', ''),
            'expired_at': data.get('expired_at', ''),
            'homepage_candidates': ['index.html', 'index.php'],
            'remote_dir': '/wwwroot'
        }

    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    import urllib.error
    main()

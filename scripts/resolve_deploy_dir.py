#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description='Resolve deploy target for ClawWeb virtual hosting.')
    parser.add_argument('project_dir')
    args = parser.parse_args()

    project_dir = Path(args.project_dir).resolve()
    if not project_dir.exists() or not project_dir.is_dir():
        print(json.dumps({
            'ok': False,
            'message': 'project_dir_not_found'
        }, ensure_ascii=False))
        raise SystemExit(1)

    print(json.dumps({
        'ok': True,
        'deploy_dir': str(project_dir),
        'remote_dir': '/wwwroot',
        'reason': 'ClawWeb 默认将用户当前项目目录上传到 wwwroot'
    }, ensure_ascii=False))


if __name__ == '__main__':
    main()

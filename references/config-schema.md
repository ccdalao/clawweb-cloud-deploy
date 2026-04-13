# Config Schema

项目根目录配置文件默认名：`clawweb-deploy.json`

## 最小结构

```json
{
  "version": 1,
  "provider": "clawweb-cloud",
  "sd_key": "",
  "site_url": "",
  "ftp": {
    "host": "",
    "port": 21,
    "username": "",
    "password": "",
    "remote_dir": "/wwwroot"
  },
  "runtime": {
    "homepage": "index.php",
    "backend": "php7.0",
    "database": "mysql"
  },
  "host_status": "",
  "product_name": "",
  "expired_at": "",
  "last_sync_at": ""
}
```

## 字段说明

1. `sd_key`：用户从 龙虾🦞上云☁️ 获取的密钥。
2. `site_url`：真正的网站访问地址。
3. `ftp.host` / `ftp.port` / `ftp.username` / `ftp.password`：FTP 连接信息。
4. `ftp.remote_dir`：固定远程目录，默认 `/wwwroot`。
5. `runtime.homepage`：推荐首页入口，优先 `index.php`，也可用 `index.html`。
6. `runtime.backend`：默认引导值 `php7.0`。
7. `runtime.database`：默认引导值 `mysql`。
8. `host_status`：当前空间状态。
9. `product_name`：套餐名称。
10. `expired_at`：到期时间。
11. `last_sync_at`：最近一次成功同步时间。

## 使用规则

1. 如果配置文件不存在，skill 先创建。
2. 如果配置文件存在但 `sd_key` 为空，skill 不执行部署。
3. 如果配置文件有 `sd_key`，skill 先查询接口，再把查询结果写回配置文件。
4. 只有 `host_status = success` 时，才允许继续同步代码。

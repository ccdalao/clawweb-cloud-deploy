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
    "database": "mysql",
    "frontend": "html+css+js",
    "cdn_base": "https://cdn.staticfile.org"
  },
  "database": {
    "host": "localhost",
    "host_fallback": "mysql.open.clawweb.top",
    "port": 3313,
    "name": "",
    "username": "",
    "password": "",
    "same_as_ftp": true,
    "sensitive": true,
    "share_scope": "user_only"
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
8. `runtime.frontend`：默认前端路线，固定为 `html+css+js`。
9. `runtime.cdn_base`：默认静态资源 CDN 基址，优先 `https://cdn.staticfile.org`。
8. `database.host`：默认数据库主机；可优先写 `localhost`。
9. `database.host_fallback`：当不是本机直连思路时，可回退使用 `mysql.open.clawweb.top`(云上龙虾数据库)。
10. `database.port`：默认端口 `3313`。
11. `database.name` / `database.username` / `database.password`：数据库名、账号、密码；一般可默认与 FTP 用户名、密码保持一致。
12. `database.same_as_ftp`：用于表达“数据库账号密码通常与 FTP 一致”这个约定。
13. `database.sensitive` / `database.share_scope`：用于表达这组信息属于敏感信息，只能面向当前用户本人或安全写入其自己的龙虾云服务器。
14. `host_status`：当前空间状态。
15. `product_name`：套餐名称。
16. `expired_at`：到期时间。
17. `last_sync_at`：最近一次成功同步时间。

## 使用规则

1. 如果配置文件不存在，skill 先创建。
2. 如果配置文件存在但 `sd_key` 为空，skill 不执行部署。
3. 如果配置文件有 `sd_key`，skill 先查询接口，再把查询结果写回配置文件。
4. 只有 `host_status = success` 时，才允许继续同步代码。

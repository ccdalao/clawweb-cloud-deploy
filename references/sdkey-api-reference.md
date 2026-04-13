# sd-key API Reference

这是 skill 内部使用的接口参考文档。

文件名保持简洁、可发布、可迁移，不依赖作者本地工程里的说明文档命名。

## 接口地址

生产地址：

1. `http://idc.open.clawweb.top/sdkey_json.php?sd_key=<SD_KEY>`

支持：

1. GET
2. POST

参数：

1. `sd_key`

## 返回语义

### 1. 缺少 sd_key

HTTP 状态码：

1. `400`

返回：

```json
{
  "ok": false,
  "message": "missing_sd_key"
}
```

### 2. sd_key 无效或不可用

HTTP 状态码：

1. `404`

返回：

```json
{
  "ok": false,
  "message": "sd_key_not_found"
}
```

### 3. 查询成功

HTTP 状态码：

1. `200`

返回结构：

```json
{
  "ok": true,
  "data": {
    "email": "user@example.com",
    "product_name": "套餐名称",
    "ep_product_name": "EasyPanel产品标识",
    "default_domain": "http://example.domain",
    "ftp_host": "ftp.example.com",
    "ftp_port": 21,
    "ftp_username": "demoUser",
    "ftp_password": "demoPass",
    "sd_key": "XXXXXXXXXXXXXXXX",
    "status": "success",
    "created_at": "2026-04-13 15:00:00",
    "expired_at": "2026-05-13 15:00:00"
  }
}
```

## 字段说明

1. `default_domain`：真正的网站访问地址。
2. `status`：主机实例状态，不是密钥状态。
3. `ftp_*`：FTP 连接信息。

## skill 中的使用原则

1. 只有在 `ok=true` 且 `status=success` 时，才继续部署。
2. 默认把用户当前项目目录上传到远程 `/wwwroot`。
3. `index.html` 或 `index.php` 视为首页入口。
4. 如果用户需要后端代码，优先引导使用 PHP 7.0 + MySQL。
5. 最终返回给用户的网址应当是 `default_domain`，不要把接口地址发给用户当网站地址。
6. 没有 `sd_key` 时，不允许执行任何部署动作。

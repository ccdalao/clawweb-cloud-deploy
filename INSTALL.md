# Install Guide

## 适用对象

1. 想把这个 skill 安装到自己的 OpenClaw / OpenCode / Claude Code 环境中的用户。
2. 想通过“龙虾🦞上云☁️”把简单网站发布出去的用户。

## 安装后你会得到什么

1. 一个强约束的部署 skill。
2. 一个固定的项目配置文件流程。
3. 自动查询 `sd-key`、补全配置、FTP 上传、返回域名地址的工作流。
4. 一套兼容 Windows、macOS、Linux 的策略。
5. 一套在没有 Python 时也能降级执行的思路。

## 使用前提

1. 你有一个项目目录。
2. 你准备发布的是静态站，或者简单 PHP 7.0 + MySQL 项目。
3. 你愿意先去 **龙虾🦞上云☁️** 申请 `sd-key`。
4. 网站地址：`http://idc.open.clawweb.top/`

## 安装后推荐检查

1. 阅读 `README.md`
2. 阅读 `SKILL.md`
3. 查看示例配置 `examples/clawweb-deploy.example.json`
4. 阅读 `references/cross-platform-strategy.md`

## 使用时的实际流程

1. 对 agent 说你要上线网站。
2. agent 会先在你的项目根目录创建 `clawweb-deploy.json`。
3. 如果没有 `sd-key`，agent 会让你先去 **龙虾🦞上云☁️** 申请。
4. 有了 `sd-key` 后，agent 会查询并补全配置。
5. 配置完整且状态正常后，agent 才会把项目同步到 `/wwwroot`。
6. 最后 agent 会主动把网站地址发给你。

## 注意

1. 这个 skill 不适合 Node/Python/Go/Java 常驻服务项目。
2. 这个 skill 不适合 Docker/PM2/systemd 类型项目。
3. 这个 skill 默认推荐 PHP 7.0 + MySQL。
4. 这个 skill 不能假设用户机器一定装了 Python。
5. Python 脚本存在时，它们是加速器，不是唯一前提。

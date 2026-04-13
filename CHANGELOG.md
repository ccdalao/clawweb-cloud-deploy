# Changelog

## v1.1.0

1. 强化跨平台策略，明确支持 Windows、macOS、Linux 三类环境。
2. 明确 Python 脚本只是可选执行器，不是唯一执行入口。
3. 新增 `references/cross-platform-strategy.md`。
4. 更新 `SKILL.md`、`README.md`、`INSTALL.md`，强化“无 Python 也可降级执行”的规则。

## v1.0.0

1. 确立正式 skill 名称：`clawweb-cloud-deploy`
2. 品牌文案统一为：**龙虾🦞上云☁️**
3. 固定部署配置文件名：`clawweb-deploy.json`
4. 固定远程目录：`/wwwroot`
5. 固定首页入口约定：`index.html` 或 `index.php`
6. 固定推荐技术路线：PHP 7.0 + MySQL
7. 补齐脚本：
   1. `init_config.py`
   2. `query_sdkey.py`
   3. `update_config_from_sdkey.py`
   4. `resolve_deploy_dir.py`
   5. `ftp_deploy.py`
8. 补齐文档：
   1. `README.md`
   2. `INSTALL.md`
   3. `references/config-schema.md`
   4. `references/sdkey-api-reference.md`
   5. `references/deployment-rules.md`
   6. `references/skill-design-notes.md`
9. 补齐示例配置：
   1. `examples/clawweb-deploy.example.json`
10. 强化规则：没有 `sd-key` 不允许继续任何部署动作。

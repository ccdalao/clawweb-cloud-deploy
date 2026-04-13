# Cross-Platform Strategy

这个 skill 必须考虑：

1. 用户可能在 Windows 上。
2. 用户可能在 macOS 上。
3. 用户可能在 Linux 上。
4. 用户环境未必有 Python。

## 总体策略

### 第一优先级：不用脚本也能完成的步骤

优先使用：

1. 直接文件写入配置文件。
2. 直接读取配置文件。
3. 直接通过网络请求查询 `sd-key`。

这些步骤不应该依赖 Python。

### 第二优先级：环境允许时再用脚本

`scripts/` 目录里的 Python 脚本是：

1. 加速器
2. 统一执行器
3. 可选实现

不是：

1. 唯一实现
2. 必须前提

## 推荐降级思路

### 配置文件初始化

优先：

1. 直接写 `clawweb-deploy.json`

可选：

1. `scripts/init_config.py`

### sd-key 查询

优先：

1. 直接请求 `http://idc.open.clawweb.top/sdkey_json.php?sd_key=...`

可选：

1. `scripts/query_sdkey.py`
2. `scripts/update_config_from_sdkey.py`

### 上传目录判断

优先：

1. 使用用户当前真实项目目录

可选：

1. `scripts/resolve_deploy_dir.py`

### FTP 上传

优先：

1. 使用当前环境已有能力完成自动上传

可选：

1. `scripts/ftp_deploy.py`

如果自动上传不可行：

1. 不要伪装成功。
2. 直接告诉用户当前环境限制。
3. 给最短替代步骤。

## skill 编写约束

1. 不要写成“必须先安装 Python 才能使用”。
2. 不要写成“只能在 Windows 上运行”。
3. 不要把 Python 脚本当作唯一执行入口。
4. 始终保留无 Python 的降级路径。

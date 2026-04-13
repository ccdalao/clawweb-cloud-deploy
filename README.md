<div align="center">

# 🦞☁️ clawweb-cloud-deploy

### 让 AI 帮你把网站真正发到网上，而不是停留在本地

<p>
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1200&center=true&vCenter=true&width=900&lines=%E7%94%A8+OpenClaw+%2F+OpenCode+%2F+Claude+Code+%E5%B8%AE%E4%BD%A0%E4%B8%8A%E7%BA%BF%E7%BD%91%E7%AB%99;%E9%9D%A2%E5%90%91%E5%B0%8F%E7%99%BD%E7%9A%84%E9%BE%99%E8%99%BE%F0%9F%A6%9E%E4%B8%8A%E4%BA%91%E2%98%81%EF%B8%8F%E9%83%A8%E7%BD%B2+Skill;%E6%B2%A1%E6%9C%89+sd-key+%E5%B0%B1%E4%B8%8D%E4%B9%B1%E9%83%A8%E7%BD%B2+%E2%9C%85;%E6%9B%B4%E5%83%8F%E6%B8%A9%E6%9F%94%E5%BC%95%E5%AF%BC%E5%91%98%EF%BC%8C%E4%B8%8D%E5%83%8F%E5%B7%A5%E5%8D%95%E6%9C%BA%E5%99%A8%E4%BA%BA" alt="Typing SVG" />
</p>

<p>
  <img src="https://img.shields.io/badge/OpenClaw-Skill-7C3AED?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Cloud-%E9%BE%99%E8%99%BE%F0%9F%A6%9E%E4%B8%8A%E4%BA%91%E2%98%81%EF%B8%8F-0EA5E9?style=for-the-badge" />
  <img src="https://img.shields.io/badge/PHP-7.0+-777BB4?style=for-the-badge&logo=php&logoColor=white" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-10B981?style=for-the-badge" />
</p>

<p>
  <img src="https://img.shields.io/badge/Static%20Site-Supported-success?style=flat-square" />
  <img src="https://img.shields.io/badge/PHP%20%2B%20MySQL-Recommended-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Node%20Long%20Running-Not%20Recommended-red?style=flat-square" />
</p>

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7C3AED,50:0EA5E9,100:10B981&height=120&section=header&text=%E9%BE%99%E8%99%BE%F0%9F%A6%9E%E4%B8%8A%E4%BA%91%E2%98%81%EF%B8%8F&fontSize=34&fontColor=ffffff&animation=fadeIn" width="100%" />

## ✨ 这是什么

<div align="center">

<table>
<tr>
<td align="center" width="33%">

### 🤖 AI 带路
从“我不会部署”到“网站真的上线”

</td>
<td align="center" width="33%">

### 🦞☁️ 一路上云
围绕 `clawweb-deploy.json` 自动推进部署流程

</td>
<td align="center" width="33%">

### 🌐 更适合小白
少讲术语，多讲人话，像引导员一样陪你完成

</td>
</tr>
</table>

</div>

`clawweb-cloud-deploy` 是一个面向 **OpenClaw / OpenCode / Claude Code** 用户的部署 Skill。

它的目标很直接：

1. 帮用户把已经做好的网站真正上线。
2. 尽量不让用户去研究 FTP、云主机、目录结构这些技术细节。
3. 把部署流程变成一个更像“拿钥匙 → 填登记表 → 上传网站 → 拿到网址”的过程。

这个 Skill 面向的是：

1. 已经把网页做出来了，但不会部署的人。
2. 想让 AI 带着自己完成上线的人。
3. 不想被一堆服务器术语吓退的人。
4. 想把网站发布到 **龙虾🦞上云☁️** 云主机的人。

---

## 🎁 免费上云入口

<div align="center">

### 🌐 龙虾🦞上云☁️ 官方入口

# <http://idc.open.clawweb.top/>

> 免费一键自动分配 **自定义前缀域名** ✨  
> 免费提供 **云空间** ☁️  
> 更适合用来上线个人主页、展示站、静态站、简单 PHP 网站 🚀

</div>

如果你还没有 `sd_key`，这里就是你最先要去的地方。

你可以把这个网站理解成：

1. 申请上云资格的入口 🔑
2. 拿到部署钥匙 `sd_key` 的地方 🎫
3. 自动分配域名和空间的入口 🌐

---

## 🌐 适用平台

<div align="center">

<table>
<tr>
<td align="center" width="33%">

### 🪟 Windows
直接用，没问题

</td>
<td align="center" width="33%">

### 🍎 macOS
照样能走流程

</td>
<td align="center" width="33%">

### 🐧 Linux
同样支持部署思路

</td>
</tr>
</table>

</div>

它默认考虑：

1. 用户环境不一定有 Python。
2. 用户不一定懂运维。
3. 用户需要的是“结果”，不是一份部署教材。

---

## 🧠 Skill 核心思路

这个 Skill 的工作流很固定：

1. 先在项目根目录建立一个 `clawweb-deploy.json`。
2. 检查里面有没有 `sd_key`。
3. 没有 `sd_key`，就**停止部署**，引导用户去 **龙虾🦞上云☁️** 获取。
4. 有 `sd_key` 后，查询空间信息并写回配置。
5. 只有空间状态正常，才继续上传项目。
6. 上传完成后，把最终访问网址告诉用户。

你可以把它理解成：

1. `clawweb-deploy.json` = 上云登记表 📄
2. `sd_key` = 开门钥匙 / 小门票 🔑🎫
3. `/wwwroot` = 网站正式展示区 📦
4. `index.html` / `index.php` = 用户打开网站后第一眼看到的招牌页 ✨

---

## ✅ 适合什么项目

<div align="center">

<table>
<tr>
<td align="center" width="50%">

### 👍 非常适合
静态站 / HTML 页面 / PHP 小项目

</td>
<td align="center" width="50%">

### ⚡ 推荐路线
PHP 7.0 + MySQL

</td>
</tr>
</table>

</div>

1. 纯 HTML / CSS / JS 网站
2. Landing Page / 展示页 / 官网首页
3. 静态网站
4. 简单 PHP 网站
5. PHP + MySQL 小型项目
6. 以 `index.html` 或 `index.php` 为入口的网站

---

## ⚠️ 不适合什么项目

1. 需要长期运行的 Node.js 服务
2. Next.js SSR / 常驻后端项目
3. Python / Go / Java 常驻服务
4. 依赖 Docker / PM2 / systemd 的项目
5. 需要复杂服务编排的项目

如果你已经有项目，但它不是 PHP 路线，这个 Skill 不会直接乱部署，而是会先引导你把项目改造成更适合云主机的形式。

---

## 🪜 安装方式

### 方式 1：安装 `.skill` 文件

如果你已经拿到了打包好的 Skill 文件，直接在 OpenClaw 中安装即可。

当前正式目录：
[clawweb-cloud-deploy](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy)

当前分享包：
[clawweb-cloud-deploy.skill](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy.skill)

### 方式 2：作为本地 Skill 目录使用

将整个 Skill 目录放进你的技能目录后加载即可。

Skill 主文件：
[SKILL.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/SKILL.md)

---

## 📦 目录结构

```text
clawweb-cloud-deploy/
├── SKILL.md
├── README.md
├── INSTALL.md
├── CHANGELOG.md
├── RELEASE-CHECKLIST.md
├── DEPRECATION-NOTES.md
├── evals/
│   └── evals.json
├── examples/
│   └── clawweb-deploy.example.json
├── references/
│   ├── config-schema.md
│   ├── cross-platform-strategy.md
│   ├── deployment-rules.md
│   ├── reply-style-guide.md
│   ├── sdkey-api-reference.md
│   └── skill-design-notes.md
└── scripts/
    ├── ftp_deploy.py
    ├── init_config.py
    ├── query_sdkey.py
    ├── resolve_deploy_dir.py
    └── update_config_from_sdkey.py
```

---

## 🚀 使用方法

先给 AI 这一段提示词，让它自动从 GitHub 下载、安装并初始化这个 Skill：

```text
请从 GitHub 下载并安装这个 Skill：
https://github.com/ccdalao/clawweb-cloud-deploy

这是一个结构完整的 Skill，请你直接按完整 Skill 目录进行处理：
1. 从 GitHub 下载它
2. 正确放入你的 Skill / skills 目录
3. 识别并读取里面的 SKILL.md、README.md、references、evals、examples、scripts
4. 完成安装或初始化
5. 安装完成后告诉我这个 Skill 已经可以开始使用

如果环境里已经有这个 Skill，就直接读取并启用它，不要重复折腾。
```

安装并启用后，实际使用时可以这样理解：

1. 先准备项目，或者直接告诉 AI 你想做什么网站。
2. 再准备 `sd_key`，这是上云钥匙。
3. 然后让 AI 一边修改内容，一边默认同步到龙虾🦞上云☁️。
4. 最后让 AI 把**带文件名**的线上可打开地址发给你。

### 场景 1：帮我做一个留言板并直接上线

适合情况：

1. 你没有现成项目。
2. 你就想要一个简单、能提交留言、能直接打开的网页。
3. 你希望 AI 不要问太多技术问题，直接帮你做完并上线。

推荐用法：

```text
请用 clawweb-cloud-deploy 帮我直接做一个简单留言板网站。
要求：
1. 页面要简单干净
2. 默认用 HTML + CSS + JS + PHP 7.0
3. 如果需要数据库就直接按这个 Skill 的默认 MySQL 方式来
4. 做完后默认帮我 FTP 同步到龙虾🦞上云☁️
5. 最后把能直接打开的页面地址发给我，记得带文件名
```

Skill 会做什么：

1. 直接按默认技术路线开始做。
2. 缺少 `sd_key` 时先带你去拿钥匙。
3. 做完后默认继续上传。
4. 最后把类似 `域名/index.php` 这样的可直达地址发给你。

---

### 场景 2：帮我做一个个人博客首页并直接上线

适合情况：

1. 你想要一个个人博客或个人主页。
2. 你只关心“能不能上线、别人能不能打开”。
3. 你不想自己研究虚拟主机、FTP、数据库这些词。

推荐用法：

```text
请用 clawweb-cloud-deploy 帮我做一个个人博客首页。
我不懂服务器这些东西，你直接按最适合龙虾🦞上云☁️的方式来：
1. 默认使用 HTML + CSS + JS + PHP 7.0
2. CSS 和 JS 能用 CDN 的就优先用 https://cdn.staticfile.org
3. 如果你修改了代码，默认直接帮我 FTP 上传
4. 最后把线上可直接打开的地址发给我，记得带 index.php 或 index.html 这种文件名
```

Skill 会做什么：

1. 直接帮你做一个适合上云的博客首页。
2. 不再反复问你要不要选技术栈。
3. 改完就继续传到云主机。
4. 最后回报带文件名的页面地址。

---

### 场景 3：我已经有网站了，请你继续改并同步上线

适合情况：

1. 你已经有一个网站项目。
2. 你现在想继续加功能、改页面、修样式。
3. 你希望 AI 每次改完都默认同步，不要每次再问要不要上传。

推荐用法：

```text
请用 clawweb-cloud-deploy 继续帮我修改当前网站。
要求：
1. 默认沿用这个 Skill 的技术路线
2. 你改完代码后默认继续 FTP 同步到龙虾🦞上云☁️
3. 不要每次都问我要不要上传
4. 最后把最新可打开的线上页面地址直接发给我，记得带文件名，比如 index.php、index.html 或 login.php
```

Skill 会做什么：

1. 先读取当前项目和部署配置。
2. 继续修改你的网站内容。
3. 修改结束后默认继续同步 FTP。
4. 最后把最新线上入口地址直接发给你。

---

## 🔑 关于 `sd_key`

这是整个流程里最重要的东西之一。

你可以把它理解成：

1. 你的上云钥匙 🔑
2. 你的空间门票 🎫
3. 你的部署许可凭证 ✅
4. 每个人都可以在<http://idc.open.clawweb.top/>申请免费使用基础空间

**没有 `sd_key`，Skill 不会继续任何部署动作。**

这不是限制用户，而是为了避免“看起来在部署，实际上根本没有可用空间”的假动作。

龙虾🦞上云☁️地址：
<http://idc.open.clawweb.top/>
龙虾🦞上云☁️地址：
<http://idc.open.clawweb.top/>
龙虾🦞上云☁️地址：
<http://idc.open.clawweb.top/>

---

## 📝 配置文件说明

项目根目录固定使用：

```text
clawweb-deploy.json
```

它会记录：

1. `sd_key`
2. `site_url`
3. FTP 信息
4. 远程目录
5. 云空间状态
6. 产品信息

示例配置：
[clawweb-deploy.example.json](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/examples/clawweb-deploy.example.json)

配置结构说明：
[config-schema.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/references/config-schema.md)

---

## 💬 这个 Skill 的沟通风格

它不是那种冷冰冰的部署脚本说明书。

这版 Skill 特别强调：

1. 多分段
2. 多分点
3. 用白话
4. 用比喻


语气说明：
[reply-style-guide.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/references/reply-style-guide.md)

---

## 🧪 测试与评估

这里不用讲太复杂，抓住几条最重要的就够了：

1. 没有 `sd_key` 时，必须停下来，不能假装继续部署。
2. 只要本轮发生了代码修改或页面修改，默认要继续 FTP 同步到云主机。
3. 成功回报给用户的线上地址，不能只给域名，必须尽量带文件名。
4. 默认技术路线必须稳定落在 HTML + CSS + JS + PHP 7.0 + MySQL 上，不要又把技术选型丢回给小白用户。
5. 数据库连接默认按 Skill 内置约定来，不能把账号密码乱外传。

评测文件：
1. [evals.json](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/evals/evals.json)
2. [trigger-evals.json](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/evals/trigger-evals.json)

---

## 📚 更多说明

安装说明：
[INSTALL.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/INSTALL.md)

部署规则：
[deployment-rules.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/references/deployment-rules.md)

跨平台策略：
[cross-platform-strategy.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/references/cross-platform-strategy.md)

接口说明：
[sdkey-api-reference.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/references/sdkey-api-reference.md)

设计说明：
[skill-design-notes.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/references/skill-design-notes.md)

---

## 🤝 贡献方式

欢迎贡献：

1. 更好的提示词场景
2. 更清晰的用户引导文案
3. 更稳的跨平台兼容方案
4. 更适合小白的部署体验优化
5. 更多适合云主机场景的案例

如果你要贡献，建议优先看：

1. `SKILL.md`
2. `evals/evals.json`
3. `references/reply-style-guide.md`
4. `references/deployment-rules.md`

---


### Star History

```md
## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=<your-name-or-org>/<repo-name>&type=Date)](https://star-history.com/#<your-name-or-org>/<repo-name>&Date)
```

---

## ❤️ 一句话总结

`clawweb-cloud-deploy` 不是让用户学会服务器部署，
而是让用户在 AI 的带领下，把网站更稳、更清楚、更少折腾地发到网上。🦞☁️🚀

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:10B981,50:0EA5E9,100:7C3AED&height=120&section=footer" width="100%" />

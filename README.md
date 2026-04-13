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

<div align="center">

<table>
<tr>
<td align="center" width="33%">

### 1️⃣ 准备项目
有代码就直接用，没有也可以先建入口

</td>
<td align="center" width="33%">

### 2️⃣ 获取 `sd_key`
去龙虾🦞上云☁️拿到部署钥匙

</td>
<td align="center" width="33%">

### 3️⃣ 继续上线
查询空间 → 上传网站 → 拿到网址

</td>
</tr>
</table>

</div>

### 场景 1：空白项目使用

适合情况：

1. 你现在还没有网站文件。
2. 你只是知道“我想做一个能上线的网站”。

推荐用法：

```text
请用 clawweb-cloud-deploy 帮我做一个可以上线的网站，并按龙虾🦞上云☁️的方式准备部署。
```

Skill 会做什么：

1. 先帮你建立部署入口。
2. 告诉你需要准备什么网站内容。
3. 如果没有 `sd_key`，会先引导你去申请。
4. 不会假装已经能直接上线。

---

### 场景 2：已经有项目了使用

适合情况：

1. 你已经有 HTML、静态站，或者 PHP 项目。
2. 你想直接把它放到网上。

推荐用法：

```text
请用 clawweb-cloud-deploy 帮我把当前项目上线到龙虾🦞上云☁️，并一步一步带我完成。
```

或者：

```text
我已经有网站项目了，请用 clawweb-cloud-deploy 帮我部署，说明白一点，我不懂服务器。
```

Skill 会做什么：

1. 检查项目根目录。
2. 建立或读取 `clawweb-deploy.json`。
3. 检查有没有 `sd_key`。
4. 有的话继续查询空间信息。
5. 状态正常就把项目传到 `/wwwroot`。
6. 最后把网站地址发给你。

---

### 场景 3：已经有项目了，但不是 PHP 项目

适合情况：

1. 你已经有一个项目。
2. 但它是 Next.js、Node、或其他不适合当前云主机的路线。
3. 你仍然想把它改造成适合这个空间的形式。

推荐用法：

```text
请用 clawweb-cloud-deploy 帮我检查当前项目是否适合龙虾🦞上云☁️。如果不适合，请直接把项目改造成更适合 PHP 7.0 + MySQL 的实现方式，并继续按这个方向带我部署。
```

或者更直接一点：

```text
这个项目现在不是 PHP 项目。请你先根据当前功能，把它改写成适合云主机部署的 PHP 版本，再继续用 clawweb-cloud-deploy 帮我上线。
```

Skill 的处理原则：

1. 不会硬把不适合的项目直接部署上去。
2. 会先明确告诉用户：当前项目不适合这类云主机。
3. 然后引导用户把路线改成 **PHP 7.0 + MySQL**。
4. 再继续按云主机能接受的形式部署。

---

## 🔑 关于 `sd_key`

这是整个流程里最重要的东西之一。

你可以把它理解成：

1. 你的上云钥匙 🔑
2. 你的空间门票 🎫
3. 你的部署许可凭证 ✅

**没有 `sd_key`，Skill 不会继续任何部署动作。**

这不是限制用户，而是为了避免“看起来在部署，实际上根本没有可用空间”的假动作。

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
5. 空间状态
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
5. 多一点温柔引导感
6. 像客服姐姐一样带用户往下走，但不丢规则

语气说明：
[reply-style-guide.md](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/references/reply-style-guide.md)

---

## 🧪 测试与评估

这个 Skill 已经加入多种典型场景测试，包括：

1. 没有 `sd_key` 时必须阻断
2. 已有静态项目时继续部署
3. 已有 PHP 项目时继续部署
4. 非 PHP 项目时先转路线
5. 用户要求“说人话”
6. 用户要求“更像客服姐姐”

评测文件：
[evals.json](file:///E:/000DeepLearn_DDD/A_clawwebtop/skills/clawweb-cloud-deploy/evals/evals.json)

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

## 📌 推荐仓库底部功能区

你把这个 README 放到 GitHub 后，仓库底部建议再配上这些内容：

1. Contributors
2. Star History
3. License
4. Issues / Discussions

### Contributors

如果仓库公开，可以放：

```md
## Contributors

<a href="https://github.com/<your-name-or-org>/<repo-name>/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=<your-name-or-org>/<repo-name>" />
</a>
```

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

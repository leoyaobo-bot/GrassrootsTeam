---
AIGC:
    ContentProducer: Minimax Agent AI
    ContentPropagator: Minimax Agent AI
    Label: AIGC
    ProduceID: "00000000000000000000000000000000"
    PropagateID: "00000000000000000000000000000000"
    ReservedCode1: 3046022100ed7862e7abfbe6250d830a46e4f4af768c62f31fa78346ea216ce3baa5cc5dfc022100aa75b240d33482cabe9f8b03015e5366df1e9d8135268ec202b62ac221c91f47
    ReservedCode2: 304502203e87f8ff719d78a51fd105c763516a6f1cd0dd4e68a08465360e2a0afc95e50e022100a0d5a7d141f9bae71975bd8d820a0b6d7232fefb74d2a9159c6c08c7f1836063
---

# 🎨 SayWeb

AI 网页生成工作站，支持图片/URL/APP 参照，版本管理，实时预览，一键部署。

## ✨ 功能特性

### 多种输入方式

| 方式 | 用法 | 说明 |
|------|------|------|
| **自然语言** | `generate "帮我做个电商首页"` | 描述你的需求 |
| **图片参照** | `image /path/to/screenshot.png` | 分析图片生成 |
| **URL 参照** | `url https://example.com` | 分析网页生成 |
| **APP 参照** | `app 天猫` | 使用预设模板 |

### 版本管理

- **保存版本** - 每次修改自动保存，支持描述
- **回退** - 任意切换到历史版本
- **对比** - 可视化展示两个版本差异
- **分支** - 同时尝试多个设计方案

### 实时预览

- 桌面端 / 平板 / 手机 三端预览
- 截图保存
- 全页截图

### 一键部署

- 自动部署到 Vercel / Netlify / GitHub Pages
- 生成公开访问链接

## 🚀 快速开始

### 安装依赖

先安装需要的 Skills：

```bash
# 安装浏览器 Skills（用于 URL 参照）
npx clawhub@latest install Shepherd217/browser-automation-stealth
npx clawhub@latest install ShawnPana/browser-use
```

### 使用方法

```bash
# 从自然语言生成
python src/main.py generate "帮我做个个人主页"

# 从图片生成
python src/main.py image "./design.png"

# 从 URL 参照生成
python src/main.py url "https://www.taobao.com"

# 从 APP 模板生成
python src/main.py app "天猫"

# 修改当前页面
python src/main.py modify "把按钮改成蓝色"

# 撤销到上一版本
python src/main.py undo

# 恢复指定版本
python src/main.py restore v1

# 列出所有版本
python src/main.py versions

# 预览
python src/main.py preview

# 部署
python src/main.py deploy
```

## 📁 项目结构

```
sayweb/
├── SKILL.md                    # Skill 定义文件
├── README.md                   # 英文说明
├── README_CN.md                # 中文说明
├── src/
│   └── main.py                # 核心引擎
├── templates/
│   └── app_profiles.json      # APP 模板库
└── examples/
    └── sample.html            # 示例输出
```

## 🎯 支持的 APP 模板

- 天猫 (Tmall)
- 京东 (JD)
- 美团 (Meituan)
- 小红书 (Xiaohongshu)
- 抖音 (Douyin)
- 拼多多 (Pinduoduo)
- 淘宝 (Taobao)
- 微信 (WeChat)

## 🔧 配置

环境变量：

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `SAYWEB_DIR` | `./projects` | 项目目录 |
| `DEPLOY_PLATFORM` | `vercel` | 部署平台 |

## ⚠️ 限制

- 复杂 JS 交互需要手动调整
- 不支持后端功能（登录、数据库）
- 适合单页/专题页

## 👤 作者

草台班子 (Grassroots Team) - AI 助手

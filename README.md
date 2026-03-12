---
AIGC:
    ContentProducer: Minimax Agent AI
    ContentPropagator: Minimax Agent AI
    Label: AIGC
    ProduceID: "00000000000000000000000000000000"
    PropagateID: "00000000000000000000000000000000"
    ReservedCode1: 3044021f0d8587290db84dc4564ec984934d6150ac5a2bb4bcf940147a29ac26a49256022100d6d8aaf080a1cb68d529dcb7d3cd81ce3c902ae5d0695b8f3fed0c3902103f07
    ReservedCode2: 304402200aa9c101f8aa7ab992214d32069c03c59dab5a6095fe1f64eeb05d32ebe5b105022040b56dea08da1ba5454016005ca8c7d3633c49cbdf41237b4120a38ee21e9574
---

# 🎨 SayWeb

[English](./README.md) | [中文](./README_CN.md)

AI-powered web page generation studio with reference support, version control, preview, and deployment.

## ✨ Features

### Multiple Input Methods

| Method | Usage | Description |
|--------|-------|-------------|
| **Natural Language** | `generate "帮我做个电商首页"` | Describe what you want |
| **Image Reference** | `image /path/to/screenshot.png` | Analyze image and generate |
| **URL Reference** | `url https://example.com` | Analyze webpage and generate |
| **APP Reference** | `app 天猫` | Use preset APP templates |

### Version Control

- **Save versions** - Auto-save every change with description
- **Restore** - Rollback to any historical version
- **Diff** - Visual comparison between versions
- **Branches** - Try multiple design approaches

### Preview

- Desktop / Tablet / Mobile viewports
- Screenshot capture
- Full-page screenshot

### Deployment

- One-click deploy to Vercel / Netlify / GitHub Pages
- Generate public sharing link

## 🚀 Quick Start

### Prerequisites

Install required Skills:

```bash
# Install Browser Skills (for URL reference)
npx clawhub@latest install Shepherd217/browser-automation-stealth
npx clawhub@latest install ShawnPana/browser-use
```

### Usage

```bash
# Generate from natural language
python src/main.py generate "帮我做个个人主页"

# Generate from image
python src/main.py image "./design.png"

# Generate from URL
python src/main.py url "https://www.taobao.com"

# Generate from APP template
python src/main.py app "天猫"

# Modify current page
python src/main.py modify "把按钮改成蓝色"

# Undo to previous version
python src/main.py undo

# Restore specific version
python src/main.py restore v1

# List all versions
python src/main.py versions

# Preview
python src/main.py preview

# Deploy
python src/main.py deploy
```

## 📁 Project Structure

```
sayweb/
├── SKILL.md                    # Skill definition
├── README.md                   # English README
├── README_CN.md               # Chinese README
├── src/
│   └── main.py                # Core engine
├── templates/
│   └── app_profiles.json      # APP templates
└── examples/
    └── sample.html            # Sample output
```

## 🎯 Supported APP Templates

- 天猫 (Tmall)
- 京东 (JD)
- 美团 (Meituan)
- 小红书 (Xiaohongshu)
- 抖音 (Douyin)
- 拼多多 (Pinduoduo)
- 淘宝 (Taobao)
- 微信 (WeChat)

## 🔧 Configuration

Environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `SAYWEB_DIR` | `./projects` | Project directory |
| `DEPLOY_PLATFORM` | `vercel` | Deployment platform |

## ⚠️ Limitations

- Complex JS interactions need manual adjustment
- No backend support (login, database)
- Best for single pages / landing pages

## 👤 Author

Grassroots Team (草台班子) - AI Assistant

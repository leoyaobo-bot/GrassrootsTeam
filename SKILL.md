---
AIGC:
    ContentProducer: Minimax Agent AI
    ContentPropagator: Minimax Agent AI
    Label: AIGC
    ProduceID: "00000000000000000000000000000000"
    PropagateID: "00000000000000000000000000000000"
    ReservedCode1: 3045022100e52c970efd1ef6e6406b7ed736530279e924b64ae253aca27ecf4afed07e3ceb02202a855725f44e9d0092b583dfa6cd7a375348bd7f2ac659d68ed246b8aa42cabc
    ReservedCode2: 3045022020b428c17326372cf7ad416ccea3156241cf76c34eafe37a7edd79616b52f0f4022100999de7fafa5621da3b5e58477e89b6d6bd0c0b0fef134900079d5226aa418b41
---

# 🗣️ SayWeb

---

## When to Use

Use SayWeb when you need to:
- Generate a webpage without writing code
- Create a page based on a design screenshot
- Clone a website's style
- Quickly prototype a landing page
- Build pages from 40+ built-in APP templates

---

## Trigger Words

```
generate a webpage, create a page, build a page, make a website
like [URL], like [APP name], similar to [website]
from this image, based on this screenshot
change color to [color], modify the layout, update the style
deploy the page, publish this page
go back, undo, restore version
```

---

## How It Works

```
You say: "Create an e-commerce homepage"
         ↓
SayWeb analyzes your request
         ↓
Chooses appropriate template/AI model
         ↓
Generates complete HTML/CSS code
         ↓
You get: A ready-to-use webpage! 🎉
```

---

## Features

### 1. Natural Language Generation
Just describe what you want:
```
"Create a landing page for my startup"
"Make a personal portfolio with dark theme"
"Build an online store with product grid"
```

### 2. Image Reference
Upload a screenshot, SayWeb learns from it:
```
[Upload design.png]
→ Analyzes layout, colors, components
→ Generates similar webpage
```

### 3. URL Reference
Give it a URL, it clones the style:
```
"Like https://www.taobao.com"
→ Opens in stealth browser
→ Analyzes structure & style
→ Generates similar page
```

### 4. APP Templates (40+)
Built-in templates for popular apps:
```
WeChat, Instagram, TikTok, Amazon, Uber, Netflix,
PayPal, Stripe, YouTube, Spotify, and more...
```

### 5. Version Control
Every change saved. Go back anytime:
```
v1: Initial version
v2: Changed to blue theme
v3: Added contact form

"Go back to v1" → Restores previous version
```

### 6. Live Preview
See your page on:
- 📱 Mobile (375px)
- 📟 Tablet (768px)
- 💻 Desktop (1920px)

### 7. One-Click Deploy
```
"Deploy"
→ Packages your code
→ Uploads to Vercel/Netlify
→ Returns public URL
```

---

## Supported AI Models

**Auto-detects** whatever AI model you have configured:

| Model | Provider | Vision |
|-------|----------|--------|
| GPT-4o | OpenAI | ✅ |
| Claude Sonnet 4 | Anthropic | ✅ |
| Qwen Turbo/Max | Alibaba | ✅ |
| MiniMax | MiniMax | ✅ |
| Doubao | ByteDance | ✅ |
| Kimi | Moonshot | ✅ |
| GLM-4 | Zhipu | ✅ |
| DeepSeek | DeepSeek | ❌ |
| Hunyuan | Tencent | ✅ |
| Wenxin | Baidu | ❌ |

---

## Examples

### Example 1: Simple Generation
```
User: Create a personal portfolio page

SayWeb generates:
<!DOCTYPE html>
<html>
<head>
  <title>My Portfolio</title>
  <!-- Beautiful portfolio with:
       - Header with name & title
       - About section
       - Projects grid
       - Contact form
       - Dark theme -->
</head>
<body>...</body>
</html>
```

### Example 2: Image Reference
```
User: [Uploads design.png] 
      Make a page like this

SayWeb:
1. Analyzes image (layout, colors, fonts)
2. Extracts visual features
3. Generates similar webpage
```

### Example 3: URL Clone
```
User: Like https://www.instagram.com

SayWeb:
1. Opens Instagram (stealth mode)
2. Analyzes: stories, feed, navigation
3. Generates: similar layout & style
```

### Example 4: APP Template
```
User: Create a page like WeChat

SayWeb:
→ Loads WeChat template
→ Generates: chat UI, contacts, moments
→ Customizable colors & content
```

### Example 5: Modification
```
User: Change primary color to blue

SayWeb:
→ Updates all color variables
→ Maintains design consistency
→ Saves as new version
```

---

## Installation

```bash
# Via ClawHub
npx clawhub@latest install sayweb

# Or manually
cp -r sayweb/ $OPENCLAW_WORKSPACE/skills/
```

### Dependencies (Optional)
For URL reference feature:
```bash
npx clawhub@latest install Shepherd217/browser-automation-stealth
npx clawhub@latest install ShawnPana/browser-use
```

---

## Usage

```bash
cd sayweb/src

# Generate from words
python main.py generate "Create a landing page"

# Generate from image
python main.py image "../screenshot.png"

# Generate from URL  
python main.py url "https://example.com"

# Generate from APP
python main.py app "WeChat"

# Modify
python main.py modify "Change to dark mode"

# Undo
python main.py undo

# Preview
python main.py preview mobile

# Deploy
python main.py deploy
```

---

## Configuration

### Environment Variables

| Variable | Description |
|----------|-------------|
| `AI_MODEL` | Force specific model (default: auto-detect) |
| `OPENAI_API_KEY` | OpenAI key |
| `ANTHROPIC_API_KEY` | Anthropic key |
| `DASHSCOPE_API_KEY` | Alibaba Qwen key |
| `MINIMAX_API_KEY` | MiniMax key |
| `KIMI_API_KEY` | Kimi key |
| `VERCEL_TOKEN` | For deployment |

### Output Stack
```bash
# Default: Tailwind CSS
python main.py generate "page" --stack tailwind

# Or: Pure HTML/CSS
python main.py generate "page" --stack html

# Or: React + Tailwind
python main.py generate "page" --stack react
```

---

## File Structure

```
sayweb/
├── SKILL.md                  # This file
├── src/
│   └── main.py              # Core engine
│       ├── ai_client.py     # Multi-model AI support
│       ├── analyzer.py       # Image/URL analysis
│       ├── versioner.py      # Version control
│       └── deployer.py       # Deployment
└── templates/
    └── app_profiles.json   # 40+ APP templates
```

---

## Limitations

- Complex JavaScript interactions need manual adjustment
- Backend features (login, database) not supported
- Best for single pages and landing pages

---

## Why SayWeb?

| Feature | SayWeb | Others |
|---------|--------|--------|
| Auto-detect AI model | ✅ | ❌ |
| Image reference | ✅ | ❌ |
| URL reference | ✅ | ❌ |
| 40+ APP templates | ✅ | ❌ |
| Version control | ✅ | ❌ |
| One-click deploy | ✅ | ❌ |

---

## Author

Grassroots Team (草台班子)

---

*For learning and reference only.*

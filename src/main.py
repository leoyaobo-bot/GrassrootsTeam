#!/usr/bin/env python3
"""
SayWeb - AI Webpage Generator v3.1
Just tell it what you want, it builds the webpage.

Requirements: Python 3.7+ (no external dependencies!)
"""

import os
import re
import json
import subprocess
import base64
import urllib.request
import urllib.error
import ssl
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List
from dataclasses import dataclass, asdict

# ============== 配置 ==============
PROJECT_DIR = os.environ.get("FRONTEND_STUDIO_DIR", "./frontend-projects")
DEFAULT_STACK = "tailwind"

# ============== AI 模型配置 ==============
AI_MODELS = {
    "gpt-4o": {"provider": "openai", "vision": True},
    "gpt-4o-mini": {"provider": "openai", "vision": True},
    "claude-sonnet-4-20250514": {"provider": "anthropic", "vision": True},
    "qwen-turbo": {"provider": "qwen", "vision": True},
    "qwen-plus": {"provider": "qwen", "vision": True},
    "qwen-max": {"provider": "qwen", "vision": True},
    "abab6.5s-chat": {"provider": "minimax", "vision": True},
    "doubao-pro-32k": {"provider": "doubao", "vision": True},
    "kimi-vs": {"provider": "kimi", "vision": True},
    "glm-4-plus": {"provider": "zhipu", "vision": True},
    "deepseek-chat": {"provider": "deepseek", "vision": False},
}


def detect_available_model() -> tuple:
    """自动检测可用模型"""
    model_priority = [
        ("OPENAI_API_KEY", "gpt-4o", "openai"),
        ("ANTHROPIC_API_KEY", "claude-sonnet-4-20250514", "anthropic"),
        ("DASHSCOPE_API_KEY", "qwen-turbo", "qwen"),
        ("MINIMAX_API_KEY", "abab6.5s-chat", "minimax"),
        ("DOUBAO_API_KEY", "doubao-pro-32k", "doubao"),
        ("KIMI_API_KEY", "kimi-vs", "kimi"),
        ("ZHIPU_API_KEY", "glm-4-plus", "zhipu"),
    ]
    
    for env_var, default_model, provider in model_priority:
        if os.environ.get(env_var):
            configured_model = os.environ.get("AI_MODEL", default_model)
            if configured_model in AI_MODELS:
                return configured_model, AI_MODELS[configured_model]["provider"]
            return default_model, provider
    
    print("⚠️ 未检测到 API Key，将使用模板生成")
    return "qwen-turbo", "qwen"


# ============== 数据结构 ==============
@dataclass
class PageFeature:
    layout: List[str]
    colors: Dict[str, str]
    components: List[str]
    style: str
    fonts: List[str]


@dataclass
class Version:
    id: str
    description: str
    timestamp: str
    code: str


# ============== HTTP 工具 ==============
def http_post(url: str, data: dict, headers: dict) -> dict:
    """简单的 POST 请求"""
    try:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        req = urllib.request.Request(
            url,
            data=json.dumps(data).encode('utf-8'),
            headers=headers,
            method='POST'
        )
        
        with urllib.request.urlopen(req, context=ctx, timeout=30) as response:
            return {"success": True, "data": json.loads(response.read().decode())}
    except Exception as e:
        return {"success": False, "error": str(e)}


# ============== AI 客户端 ==============
class AIClient:
    def __init__(self):
        self.model, self.provider = detect_available_model()
        self.model_info = AI_MODELS.get(self.model, AI_MODELS["qwen-turbo"])
        
        # API Keys
        self.openai_key = os.environ.get("OPENAI_API_KEY", "")
        self.anthropic_key = os.environ.get("ANTHROPIC_API_KEY", "")
        self.qwen_key = os.environ.get("DASHSCOPE_API_KEY", "")
        self.minimax_key = os.environ.get("MINIMAX_API_KEY", "")
        self.doubao_key = os.environ.get("DOUBAO_API_KEY", "")
        self.kimi_key = os.environ.get("KIMI_API_KEY", "")
        self.zhipu_key = os.environ.get("ZHIPU_API_KEY", "")
        
        print(f"🤖 使用模型: {self.model} ({self.provider})")
    
    def generate(self, prompt: str, features: Optional[PageFeature] = None, stack: str = "tailwind") -> str:
        """生成代码"""
        full_prompt = self._build_prompt(prompt, features, stack)
        
        if self.provider == "openai":
            return self._call_openai(full_prompt, stack)
        elif self.provider == "anthropic":
            return self._call_claude(full_prompt, stack)
        elif self.provider == "qwen":
            return self._call_qwen(full_prompt, stack)
        elif self.provider == "minimax":
            return self._call_minimax(full_prompt, stack)
        elif self.provider == "doubao":
            return self._call_doubao(full_prompt, stack)
        elif self.provider == "kimi":
            return self._call_kimi(full_prompt, stack)
        elif self.provider == "zhipu":
            return self._call_zhipu(full_prompt, stack)
        else:
            return self._get_template_code(stack, features)
    
    def _build_prompt(self, prompt: str, features: Optional[PageFeature], stack: str) -> str:
        system_prompt = f"""你是一个专业的前端工程师。根据用户需求生成高质量的网页代码。

要求：
1. 使用 {stack} 技术栈
2. 代码要美观、现代化
3. 响应式设计，支持移动端
4. 使用真实的占位内容
5. 直接输出完整的 HTML 代码，不要解释

"""
        if features:
            system_prompt += f"""
参考特征：
- 布局：{', '.join(features.layout)}
- 主色：{features.colors.get('primary', '#1677FF')}
- 风格：{features.style}
- 组件：{', '.join(features.components)}
"""
        system_prompt += f"\n用户需求：{prompt}"
        return system_prompt
    
    def _call_openai(self, prompt: str, stack: str) -> str:
        if not self.openai_key:
            return self._get_template_code(stack, None)
        
        system_content = prompt.split("用户需求：")[0]
        user_content = prompt.split("用户需求：")[1] if "用户需求：" in prompt else prompt
        
        result = http_post(
            "https://api.openai.com/v1/chat/completions",
            {
                "model": "gpt-4o",
                "messages": [
                    {"role": "system", "content": system_content},
                    {"role": "user", "content": user_content}
                ],
                "temperature": 0.8,
                "max_tokens": 4000
            },
            {"Authorization": f"Bearer {self.openai_key}", "Content-Type": "application/json"}
        )
        
        if result.get("success"):
            return self._extract_code(result["data"]["choices"][0]["message"]["content"])
        else:
            print(f"❌ OpenAI 调用.get失败: {result('error')}")
            return self._get_template_code(stack, None)
    
    def _call_qwen(self, prompt: str, stack: str) -> str:
        if not self.qwen_key:
            return self._get_template_code(stack, None)
        
        system_content = prompt.split("用户需求：")[0]
        user_content = prompt.split("用户需求：")[1] if "用户需求：" in prompt else prompt
        
        result = http_post(
            "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
            {
                "model": self.model,
                "input": {
                    "messages": [
                        {"role": "system", "content": system_content},
                        {"role": "user", "content": user_content}
                    ]
                },
                "parameters": {"temperature": 0.8, "max_tokens": 4000}
            },
            {"Authorization": f"Bearer {self.qwen_key}", "Content-Type": "application/json"}
        )
        
        if result.get("success"):
            return self._extract_code(result["data"]["output"]["choices"][0]["message"]["content"])
        else:
            print(f"❌ Qwen 调用失败: {result.get('error')}")
            return self._get_template_code(stack, None)
    
    def _call_claude(self, prompt: str, stack: str) -> str:
        if not self.anthropic_key:
            return self._get_template_code(stack, None)
        
        system_content = prompt.split("用户需求：")[0]
        user_content = prompt.split("用户需求：")[1] if "用户需求：" in prompt else prompt
        
        result = http_post(
            "https://api.anthropic.com/v1/messages",
            {
                "model": "claude-sonnet-4-20250514",
                "max_tokens": 4000,
                "system": system_content,
                "messages": [{"role": "user", "content": user_content}]
            },
            {"x-api-key": self.anthropic_key, "Content-Type": "application/json", "anthropic-version": "2023-06-01"}
        )
        
        if result.get("success"):
            return self._extract_code(result["data"]["content"][0]["text"])
        else:
            print(f"❌ Claude 调用失败: {result.get('error')}")
            return self._get_template_code(stack, None)
    
    def _call_minimax(self, prompt: str, stack: str) -> str:
        if not self.minimax_key:
            return self._get_template_code(stack, None)
        
        user_content = prompt.split("用户需求：")[1] if "用户需求：" in prompt else prompt
        
        result = http_post(
            "https://api.minimax.chat/v1/text/chatcompletion_v2",
            {
                "model": self.model,
                "messages": [{"role": "user", "content": user_content}],
                "temperature": 0.8,
                "max_tokens": 4000
            },
            {"Authorization": f"Bearer {self.minimax_key}", "Content-Type": "application/json"}
        )
        
        if result.get("success"):
            return self._extract_code(result["data"]["choices"][0]["message"]["content"])
        return self._get_template_code(stack, None)
    
    def _call_doubao(self, prompt: str, stack: str) -> str:
        if not self.doubao_key:
            return self._get_template_code(stack, None)
        
        user_content = prompt.split("用户需求：")[1] if "用户需求：" in prompt else prompt
        
        result = http_post(
            "https://ark.cn-beijing.volces.com/api/v3/chat/completions",
            {
                "model": self.model,
                "messages": [{"role": "user", "content": user_content}],
                "temperature": 0.8,
                "max_tokens": 4000
            },
            {"Authorization": f"Bearer {self.doubao_key}", "Content-Type": "application/json"}
        )
        
        if result.get("success"):
            return self._extract_code(result["data"]["choices"][0]["message"]["content"])
        return self._get_template_code(stack, None)
    
    def _call_kimi(self, prompt: str, stack: str) -> str:
        if not self.kimi_key:
            return self._get_template_code(stack, None)
        
        user_content = prompt.split("用户需求：")[1] if "用户需求：" in prompt else prompt
        
        result = http_post(
            "https://api.moonshot.cn/v1/chat/completions",
            {
                "model": "kimi-vs",
                "messages": [{"role": "user", "content": user_content}],
                "temperature": 0.8,
                "max_tokens": 4000
            },
            {"Authorization": f"Bearer {self.kimi_key}", "Content-Type": "application/json"}
        )
        
        if result.get("success"):
            return self._extract_code(result["data"]["choices"][0]["message"]["content"])
        return self._get_template_code(stack, None)
    
    def _call_zhipu(self, prompt: str, stack: str) -> str:
        if not self.zhipu_key:
            return self._get_template_code(stack, None)
        
        user_content = prompt.split("用户需求：")[1] if "用户需求：" in prompt else prompt
        
        result = http_post(
            "https://open.bigmodel.cn/api/paas/v4/chat/completions",
            {
                "model": "glm-4-plus",
                "messages": [{"role": "user", "content": user_content}],
                "temperature": 0.8,
                "max_tokens": 4000
            },
            {"Authorization": f"Bearer {self.zhipu_key}", "Content-Type": "application/json"}
        )
        
        if result.get("success"):
            return self._extract_code(result["data"]["choices"][0]["message"]["content"])
        return self._get_template_code(stack, None)
    
    def _extract_code(self, text: str) -> str:
        code_match = re.search(r'```(?:html|xml)?\s*(.*?)```', text, re.DOTALL)
        if code_match:
            return code_match.group(1).strip()
        
        if '<html' in text.lower() or '<!doctype' in text.lower():
            start = re.search(r'<(html|doctype)', text, re.I)
            if start:
                return text[start.start():]
        
        return text if '<html' in text.lower() else self._get_template_code("tailwind", None)
    
    def _get_template_code(self, stack: str, features: Optional[PageFeature]) -> str:
        primary = features.colors.get("primary", "#1677FF") if features else "#1677FF"
        
        if stack == "tailwind":
            return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generated Page</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-50 min-h-screen">
    <nav class="bg-white shadow-sm">
        <div class="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
            <h1 class="text-2xl font-bold" style="color: {primary}">My Website</h1>
            <div class="space-x-4">
                <a href="#" class="text-gray-600 hover:text-{primary}">Home</a>
                <a href="#" class="text-gray-600 hover:text-{primary}">About</a>
                <a href="#" class="text-gray-600 hover:text-{primary}">Contact</a>
            </div>
        </div>
    </nav>
    
    <main class="max-w-7xl mx-auto px-4 py-12">
        <section class="text-center mb-16">
            <h2 class="text-4xl font-bold text-gray-800 mb-4">Welcome to Our Site</h2>
            <p class="text-xl text-gray-600 mb-8">Build something amazing today</p>
            <button class="bg-{primary} text-white px-8 py-3 rounded-lg hover:opacity-90 transition">
                Get Started
            </button>
        </section>
        
        <section class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div class="bg-white rounded-xl p-6 shadow-md">
                <h3 class="text-xl font-semibold mb-2">Feature 1</h3>
                <p class="text-gray-600">Description goes here</p>
            </div>
            <div class="bg-white rounded-xl p-6 shadow-md">
                <h3 class="text-xl font-semibold mb-2">Feature 2</h3>
                <p class="text-gray-600">Description goes here</p>
            </div>
            <div class="bg-white rounded-xl p-6 shadow-md">
                <h3 class="text-xl font-semibold mb-2">Feature 3</h3>
                <p class="text-gray-600">Description goes here</p>
            </div>
        </section>
    </main>
    
    <footer class="bg-gray-800 text-white py-8 mt-16">
        <div class="max-w-7xl mx-auto px-4 text-center">
            <p>&copy; 2026 My Website. All rights reserved.</p>
        </div>
    </footer>
</body>
</html>"""
        else:
            return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generated Page</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f5f5f5; }}
        nav {{ background: white; padding: 16px 0; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .container {{ max-width: 1200px; margin: 0 auto; padding: 0 20px; }}
        h1 {{ color: {primary}; font-size: 24px; }}
        main {{ padding: 60px 20px; }}
        .hero {{ text-align: center; margin-bottom: 60px; }}
        .hero h2 {{ font-size: 48px; color: #333; margin-bottom: 16px; }}
        .hero p {{ font-size: 20px; color: #666; margin-bottom: 24px; }}
        .btn {{ background: {primary}; color: white; border: none; padding: 14px 32px; border-radius: 8px; font-size: 16px; cursor: pointer; }}
        .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px; }}
        .card {{ background: white; border-radius: 12px; padding: 24px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }}
        footer {{ background: #1a1a1a; color: white; padding: 32px 0; text-align: center; }}
    </style>
</head>
<body>
    <nav><div class="container"><h1>My Website</h1></div></nav>
    <main>
        <section class="container hero">
            <h2>Welcome</h2>
            <p>Build something amazing today</p>
            <button class="btn">Get Started</button>
        </section>
        <section class="container grid">
            <div class="card"><h3>Feature 1</h3><p>Description</p></div>
            <div class="card"><h3>Feature 2</h3><p>Description</p></div>
            <div class="card"><h3>Feature 3</h3><p>Description</p></div>
        </section>
    </main>
    <footer><div class="container">&copy; 2026</div></footer>
</body>
</html>"""


# ============== 参照分析器 ==============
class ReferenceAnalyzer:
    def __init__(self):
        self.app_templates = self._load_templates()
    
    def _load_templates(self) -> dict:
        template_file = Path(__file__).parent.parent / "templates" / "app_profiles.json"
        if template_file.exists():
            with open(template_file) as f:
                return json.load(f)
        return {}
    
    def analyze_app(self, app_name: str) -> PageFeature:
        app_key = app_name.lower().replace(" ", "")
        
        for key, template in self.app_templates.items():
            for category, apps in template.items():
                for app_key_temp, app_data in apps.items():
                    if app_key in app_key_temp or app_key_temp in app_key:
                        return PageFeature(
                            layout=app_data.get("layout", ["header", "content"]),
                            colors=app_data.get("colors", {"primary": "#1677FF"}),
                            components=app_data.get("components", ["text"]),
                            style=app_data.get("style", "modern"),
                            fonts=["system-ui"]
                        )
        
        return PageFeature(
            layout=["header", "content"],
            colors={"primary": "#1677FF", "secondary": "#FFFFFF", "background": "#F5F5F5"},
            components=["text", "image"],
            style="modern",
            fonts=["system-ui"]
        )


# ============== 版本管理 ==============
class VersionManager:
    def __init__(self, project_name: str = "default"):
        self.project_name = project_name
        self.versions_dir = Path(PROJECT_DIR) / project_name / ".versions"
        self.versions_dir.mkdir(parents=True, exist_ok=True)
        self.meta_file = self.versions_dir / "meta.json"
        self._init_meta()
    
    def _init_meta(self):
        if not self.meta_file.exists():
            self._save_meta({"versions": [], "current": None})
    
    def _load_meta(self) -> dict:
        with open(self.meta_file) as f:
            return json.load(f)
    
    def _save_meta(self, data: dict):
        with open(self.meta_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def save_version(self, code: str, description: str) -> str:
        meta = self._load_meta()
        version_id = len(meta["versions"]) + 1
        version_file = self.versions_dir / f"v{version_id}.html"
        
        with open(version_file, 'w', encoding='utf-8') as f:
            f.write(code)
        
        version_info = {
            "id": version_id,
            "description": description,
            "timestamp": datetime.now().isoformat()
        }
        
        meta["versions"].append(version_info)
        meta["current"] = version_id
        self._save_meta(meta)
        
        return f"v{version_id}"
    
    def restore_version(self, version_id: str) -> str:
        meta = self._load_meta()
        vid = version_id.replace("v", "")
        version_file = self.versions_dir / f"v{vid}.html"
        
        if not version_file.exists():
            raise ValueError(f"Version {version_id} not found")
        
        with open(version_file, encoding='utf-8') as f:
            code = f.read()
        
        meta["current"] = int(vid)
        self._save_meta(meta)
        
        return code
    
    def list_versions(self) -> List[Version]:
        meta = self._load_meta()
        return [
            Version(id=str(v["id"]), description=v["description"], timestamp=v["timestamp"], code="")
            for v in meta["versions"]
        ]


# ============== 主控制器 ==============
class SayWeb:
    def __init__(self):
        self.ai = AIClient()
        self.analyzer = ReferenceAnalyzer()
        self.version_manager = VersionManager()
        self.current_code = ""
    
    def generate(self, prompt: str, input_type: str = "text", input_data: Optional[str] = None, stack: str = "tailwind") -> str:
        """生成网页"""
        features = None
        
        if input_type == "app" and input_data:
            features = self.analyzer.analyze_app(input_data)
            prompt = f"Based on {input_data} style, generate a webpage"
        
        code = self.ai.generate(prompt, features, stack)
        
        description = f"{input_type}: {input_data or prompt[:30]}"
        self.version_manager.save_version(code, description)
        
        self.current_code = code
        return code
    
    def modify(self, instruction: str) -> str:
        """修改页面"""
        prompt = f"Current code:\n{self.current_code}\n\nUser request: {instruction}\n\nPlease modify the code and output the complete HTML."
        
        new_code = self.ai.generate(prompt, None, "tailwind")
        
        self.version_manager.save_version(new_code, instruction)
        self.current_code = new_code
        return new_code
    
    def undo(self) -> str:
        """撤销"""
        meta = self.version_manager._load_meta()
        current = meta.get("current", 1)
        
        if current > 1:
            code = self.version_manager.restore_version(f"v{current-1}")
            self.current_code = code
            return code
        
        return "Already at first version"
    
    def restore(self, version_id: str) -> str:
        """恢复版本"""
        code = self.version_manager.restore_version(version_id)
        self.current_code = code
        return code
    
    def list_versions(self) -> List[Version]:
        return self.version_manager.list_versions()


# ============== CLI ==============
def main():
    import sys
    
    if len(sys.argv) < 2:
        print("""
🗣️ SayWeb - Just tell it what you want

Usage:
  python main.py generate "Create a landing page"
  python main.py app "WeChat"
  python main.py modify "Change color to blue"
  python main.py undo
  python main.py versions
        """)
        return
    
    web = SayWeb()
    command = sys.argv[1]
    
    if command == "generate":
        prompt = " ".join(sys.argv[2:])
        code = web.generate(prompt, "text")
        print(code)
    
    elif command == "app":
        name = sys.argv[2] if len(sys.argv) > 2 else "WeChat"
        code = web.generate(f"Create page like {name}", "app", name)
        print(code)
    
    elif command == "image":
        path = sys.argv[2] if len(sys.argv) > 2 else ""
        print("📷 Image analysis not available in this version")
        print("Using template generation instead...")
        code = web.generate("Create a beautiful webpage", "text")
        print(code)
    
    elif command == "url":
        url = sys.argv[2] if len(sys.argv) > 2 else ""
        print("🌐 URL analysis not available in this version")
        print("Using template generation instead...")
        code = web.generate("Create a webpage", "text")
        print(code)
    
    elif command == "modify":
        instruction = " ".join(sys.argv[2:])
        code = web.modify(instruction)
        print(code)
    
    elif command == "undo":
        result = web.undo()
        print(result)
        if web.current_code:
            print("\n--- Restored code ---")
            print(web.current_code[:500] + "..." if len(web.current_code) > 500 else web.current_code)
    
    elif command == "restore":
        version = sys.argv[2] if len(sys.argv) > 2 else "v1"
        code = web.restore(version)
        print(code)
    
    elif command == "versions":
        versions = web.list_versions()
        for v in versions:
            print(f"  {v.id}: {v.description} ({v.timestamp})")
    
    elif command == "deploy":
        print("🚀 Deployment not available in this version")
        print(f"Code saved locally: {PROJECT_DIR}")
    
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()

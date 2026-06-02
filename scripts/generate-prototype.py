#!/usr/bin/env python3
"""
Gemini 原型生成脚本

使用 Gemini 3 API 根据 PRD 和流程图生成交互原型 HTML
"""

import os
import sys
import json
import argparse
from pathlib import Path
from typing import Optional, Dict, Any

try:
    import google.generativeai as genai
except ImportError:
    print("=" * 60)
    print("❌ 错误: 缺少依赖库 google-generativeai")
    print("=" * 60)
    print("")
    print("请先安装依赖:")
    print("")
    script_dir = Path(__file__).parent if '__file__' in globals() else Path.cwd()
    print(f"  cd {script_dir}")
    print("  pip install -r requirements.txt")
    print("")
    print("或者单独安装:")
    print("  pip install google-generativeai python-dotenv")
    print("")
    print("=" * 60)
    sys.exit(1)

try:
    from dotenv import load_dotenv
except ImportError:
    print("=" * 60)
    print("❌ 错误: 缺少依赖库 python-dotenv")
    print("=" * 60)
    print("")
    print("请先安装依赖:")
    print("")
    script_dir = Path(__file__).parent if '__file__' in globals() else Path.cwd()
    print(f"  cd {script_dir}")
    print("  pip install -r requirements.txt")
    print("")
    print("或者单独安装:")
    print("  pip install python-dotenv")
    print("")
    print("=" * 60)
    sys.exit(1)


class PrototypeGenerator:
    """Gemini 原型生成器"""

    def __init__(self, api_key: str, model_name: str = "gemini-3-pro-preview"):
        """
        初始化生成器

        Args:
            api_key: Gemini API Key
            model_name: 模型名称，默认 gemini-3-pro-preview
        """
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)

    def load_file(self, file_path: str) -> str:
        """读取文件内容"""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")

        with open(path, 'r', encoding='utf-8') as f:
            return f.read()

    def load_design_system(self) -> str:
        """加载设计系统规范"""
        script_dir = Path(__file__).parent
        design_system_path = script_dir.parent / "references" / "design-system.md"
        return self.load_file(str(design_system_path))

    def load_prototype_patterns(self) -> str:
        """加载原型组件模式"""
        script_dir = Path(__file__).parent
        patterns_path = script_dir.parent / "references" / "prototype-patterns.md"
        return self.load_file(str(patterns_path))

    def build_prompt(
        self,
        prd_content: str,
        flow_content: Optional[str] = None,
        design_system: Optional[str] = None,
        patterns: Optional[str] = None,
        custom_requirements: Optional[str] = None
    ) -> str:
        """
        构建 Gemini prompt

        Args:
            prd_content: PRD 文档内容
            flow_content: 流程图内容（可选）
            design_system: 设计系统规范（可选）
            patterns: 原型组件模式（可选）
            custom_requirements: 自定义需求（可选）
        """
        prompt_parts = [
            "# 任务：生成交互原型 HTML",
            "",
            "请根据以下 PRD 文档和设计规范，生成一个完整的、可交互的 HTML 原型。",
            "",
            "## 要求",
            "",
            "1. **完整性**：生成单个 HTML 文件，包含所有样式和脚本",
            "2. **设计一致性**：严格遵循提供的设计系统规范",
            "3. **功能完整**：实现 PRD 中描述的所有核心功能",
            "4. **响应式**：支持桌面端、平板和移动端",
            "5. **交互性**：使用原生 JavaScript 实现必要的交互逻辑",
            "6. **代码质量**：代码清晰、注释完善、符合最佳实践",
            "",
            "---",
            "",
            "## PRD 文档",
            "",
            prd_content,
            ""
        ]

        if flow_content:
            prompt_parts.extend([
                "---",
                "",
                "## 功能流程图",
                "",
                flow_content,
                ""
            ])

        if design_system:
            prompt_parts.extend([
                "---",
                "",
                "## 设计系统规范",
                "",
                "请严格遵循以下设计系统规范，包括颜色、字体、间距、圆角、阴影等：",
                "",
                design_system,
                ""
            ])

        if patterns:
            prompt_parts.extend([
                "---",
                "",
                "## 组件和模式参考",
                "",
                "以下是推荐的组件和交互模式，请参考使用：",
                "",
                patterns,
                ""
            ])

        if custom_requirements:
            prompt_parts.extend([
                "---",
                "",
                "## 额外需求",
                "",
                custom_requirements,
                ""
            ])

        prompt_parts.extend([
            "---",
            "",
            "## 输出格式",
            "",
            "请直接输出完整的 HTML 代码，格式如下：",
            "",
            "```html",
            "<!DOCTYPE html>",
            "<html lang=\"zh-CN\">",
            "<head>",
            "    <meta charset=\"UTF-8\">",
            "    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">",
            "    <title>...</title>",
            "    <style>",
            "        /* 所有 CSS 样式 */",
            "    </style>",
            "</head>",
            "<body>",
            "    <!-- HTML 结构 -->",
            "    ",
            "    <script>",
            "        // 所有 JavaScript 代码",
            "    </script>",
            "</body>",
            "</html>",
            "```",
            "",
            "重要提示：",
            "- 不要包含任何解释性文字，只输出 HTML 代码",
            "- 确保代码可以直接保存为 .html 文件并在浏览器中运行",
            "- 使用 CSS Variables 定义设计 tokens",
            "- 确保所有交互功能都能正常工作"
        ])

        return "\n".join(prompt_parts)

    def generate(
        self,
        prd_path: str,
        flow_path: Optional[str] = None,
        output_path: Optional[str] = None,
        include_design_system: bool = True,
        include_patterns: bool = True,
        custom_requirements: Optional[str] = None,
        stream: bool = True
    ) -> str:
        """
        生成原型 HTML

        Args:
            prd_path: PRD 文件路径
            flow_path: 流程图文件路径（可选）
            output_path: 输出 HTML 文件路径（可选）
            include_design_system: 是否包含设计系统规范
            include_patterns: 是否包含组件模式
            custom_requirements: 自定义需求
            stream: 是否流式输出（显示生成进度）

        Returns:
            生成的 HTML 内容
        """
        print("📖 读取 PRD 文档...")
        prd_content = self.load_file(prd_path)

        flow_content = None
        if flow_path:
            print("📖 读取流程图...")
            flow_content = self.load_file(flow_path)

        design_system = None
        if include_design_system:
            print("📖 加载设计系统规范...")
            try:
                design_system = self.load_design_system()
            except FileNotFoundError:
                print("⚠️  设计系统文件不存在，跳过")

        patterns = None
        if include_patterns:
            print("📖 加载组件模式...")
            try:
                patterns = self.load_prototype_patterns()
            except FileNotFoundError:
                print("⚠️  组件模式文件不存在，跳过")

        print("🔨 构建 prompt...")
        prompt = self.build_prompt(
            prd_content=prd_content,
            flow_content=flow_content,
            design_system=design_system,
            patterns=patterns,
            custom_requirements=custom_requirements
        )

        print(f"📊 Prompt 大小: {len(prompt)} 字符")
        print("🤖 调用 Gemini API 生成原型...")
        print("-" * 60)

        html_content = ""

        if stream:
            # 流式输出
            response = self.model.generate_content(prompt, stream=True)
            for chunk in response:
                if chunk.text:
                    html_content += chunk.text
                    print(chunk.text, end='', flush=True)
            print()
        else:
            # 一次性输出
            response = self.model.generate_content(prompt)
            html_content = response.text

        print("-" * 60)

        # 提取 HTML 代码（去除 markdown 代码块标记）
        html_content = self.extract_html(html_content)

        # 保存到文件
        if output_path:
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)

            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(html_content)

            print(f"✅ 原型已保存到: {output_path}")
            print(f"📊 文件大小: {len(html_content)} 字符")

        return html_content

    def extract_html(self, content: str) -> str:
        """从 Gemini 响应中提取 HTML 代码"""
        # 如果包含 markdown 代码块，提取其中的内容
        if "```html" in content:
            start = content.find("```html") + 7
            end = content.find("```", start)
            if end != -1:
                return content[start:end].strip()
        elif "```" in content:
            start = content.find("```") + 3
            end = content.find("```", start)
            if end != -1:
                return content[start:end].strip()

        # 如果没有代码块标记，直接返回
        return content.strip()


def main():
    """命令行入口"""
    parser = argparse.ArgumentParser(
        description="使用 Gemini 3 生成交互原型 HTML",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:

  # 基础用法（使用环境变量中的 API Key）
  python generate-prototype.py --prd prd.md --output prototype.html

  # 包含流程图
  python generate-prototype.py --prd prd.md --flow flow.md --output prototype.html

  # 指定 API Key
  python generate-prototype.py --prd prd.md --api-key YOUR_API_KEY --output prototype.html

  # 添加自定义需求
  python generate-prototype.py --prd prd.md --output prototype.html \\
      --custom "请添加暗黑模式切换功能"

  # 不使用设计系统
  python generate-prototype.py --prd prd.md --output prototype.html \\
      --no-design-system --no-patterns

环境变量:
  GEMINI_API_KEY    Gemini API Key（如果未通过 --api-key 指定）
        """
    )

    # 必需参数
    parser.add_argument(
        "--prd",
        required=True,
        help="PRD 文档路径"
    )

    # 可选参数
    parser.add_argument(
        "--flow",
        help="流程图文件路径（可选）"
    )

    parser.add_argument(
        "--output", "-o",
        help="输出 HTML 文件路径（可选，如不指定则只打印到控制台）"
    )

    parser.add_argument(
        "--api-key",
        help="Gemini API Key（可选，默认从环境变量 GEMINI_API_KEY 读取）"
    )

    parser.add_argument(
        "--model",
        default="gemini-3-pro-preview",
        help="Gemini 模型名称（默认: gemini-3-pro-preview）"
    )

    parser.add_argument(
        "--custom",
        help="自定义需求（可选）"
    )

    parser.add_argument(
        "--no-design-system",
        action="store_true",
        help="不包含设计系统规范"
    )

    parser.add_argument(
        "--no-patterns",
        action="store_true",
        help="不包含组件模式"
    )

    parser.add_argument(
        "--no-stream",
        action="store_true",
        help="禁用流式输出"
    )

    args = parser.parse_args()

    # 加载 .env 文件
    script_dir = Path(__file__).parent
    env_path = script_dir / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✅ 已加载配置文件: {env_path}")

    # 获取 API Key（优先级：命令行参数 > 环境变量 > .env 文件）
    api_key = args.api_key or os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ 错误: 未提供 Gemini API Key")
        print("")
        print("请使用以下任一方式提供 API Key:")
        print("1. 创建 .env 文件:")
        print(f"   cp {script_dir}/.env.example {script_dir}/.env")
        print("   然后编辑 .env 文件，填入你的 API Key")
        print("")
        print("2. 使用命令行参数:")
        print("   --api-key YOUR_API_KEY")
        print("")
        print("3. 设置环境变量:")
        print("   export GEMINI_API_KEY=YOUR_API_KEY")
        print("")
        print("获取 API Key: https://aistudio.google.com/app/apikey")
        sys.exit(1)

    try:
        # 创建生成器
        generator = PrototypeGenerator(
            api_key=api_key,
            model_name=args.model
        )

        # 生成原型
        html_content = generator.generate(
            prd_path=args.prd,
            flow_path=args.flow,
            output_path=args.output,
            include_design_system=not args.no_design_system,
            include_patterns=not args.no_patterns,
            custom_requirements=args.custom,
            stream=not args.no_stream
        )

        if not args.output:
            print("\n" + "=" * 60)
            print("生成的 HTML:")
            print("=" * 60)
            print(html_content)

        print("\n✅ 完成!")

    except FileNotFoundError as e:
        print(f"❌ 错误: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

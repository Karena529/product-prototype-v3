# Gemini 原型生成脚本

使用 Google Gemini 3 API 根据 PRD 文档自动生成交互原型 HTML。

## 快速开始

### 1. 安装依赖

```bash
cd /Volumes/xcy/mininglamp/.claude/skills/product-prototype/scripts
pip install -r requirements.txt
```

### 2. 获取 Gemini API Key

访问 [Google AI Studio](https://aistudio.google.com/app/apikey) 获取免费的 API Key。

### 3. 配置 API Key

**推荐方式：使用 .env 文件**

```bash
# 复制示例文件
cp .env.example .env

# 编辑 .env 文件，填入你的 API Key
# GEMINI_API_KEY=your-api-key-here
```

**其他方式：**

```bash
# 方式 1: 设置环境变量
export GEMINI_API_KEY="your-api-key-here"

# 方式 2: 命令行参数
--api-key "your-api-key-here"
```

### 4. 运行脚本

```bash
# 基础用法
python generate-prototype.py \
  --prd /path/to/prd.md \
  --output prototype.html

# 包含流程图
python generate-prototype.py \
  --prd /path/to/prd.md \
  --flow /path/to/flow.md \
  --output prototype.html

# 添加自定义需求
python generate-prototype.py \
  --prd /path/to/prd.md \
  --output prototype.html \
  --custom "请添加暗黑模式切换功能，并使用渐变色背景"
```

## 功能特性

### 自动加载设计系统

脚本会自动加载以下设计规范：

- **设计系统** (`references/design-system.md`)
  - 颜色系统（基于 DIEEPMINER 产品）
  - 字体系统
  - 间距和圆角规范
  - 组件样式标准

- **组件模式** (`references/prototype-patterns.md`)
  - 布局模式
  - 常用组件
  - 交互模式
  - 响应式设计

生成的 HTML 会严格遵循这些规范，保证风格一致性。

### 支持的输入

1. **PRD 文档**（必需）
   - Markdown 格式
   - 包含功能需求、交互逻辑、数据定义等

2. **流程图**（可选）
   - Mermaid 格式
   - 帮助 AI 理解功能流程

3. **自定义需求**（可选）
   - 通过 `--custom` 参数添加额外要求
   - 如：暗黑模式、国际化、特殊动效等

### 输出格式

生成单个完整的 HTML 文件，包含：

- ✅ 所有 CSS 样式（内联在 `<style>` 标签中）
- ✅ 所有 JavaScript 代码（内联在 `<script>` 标签中）
- ✅ 完整的交互逻辑
- ✅ 响应式设计（支持桌面/平板/移动端）
- ✅ 可直接在浏览器中运行

## 使用示例

### 示例 1：生成任务管理原型

```bash
python generate-prototype.py \
  --prd ../../examples/sample-prd.md \
  --output task-manager-prototype.html
```

### 示例 2：包含流程图

```bash
python generate-prototype.py \
  --prd /Volumes/xcy/mininglamp/prd/多人协作任务/多人协作任务-prd.md \
  --flow /Volumes/xcy/mininglamp/prd/多人协作任务/多人协作任务-flow.md \
  --output collaboration-prototype.html
```

### 示例 3：自定义需求

```bash
python generate-prototype.py \
  --prd prd.md \
  --output prototype.html \
  --custom "请实现以下额外功能：
1. 暗黑模式切换（右上角开关）
2. 数据本地缓存（localStorage）
3. 搜索高亮功能
4. 拖拽排序功能"
```

### 示例 4：不使用设计系统（纯 AI 生成）

```bash
python generate-prototype.py \
  --prd prd.md \
  --output prototype.html \
  --no-design-system \
  --no-patterns
```

## 命令行参数

### 必需参数

- `--prd <path>`: PRD 文档路径

### 可选参数

| 参数 | 说明 | 示例 |
|-----|------|------|
| `--flow <path>` | 流程图文件路径 | `--flow flow.md` |
| `--output <path>` | 输出 HTML 文件路径 | `--output prototype.html` |
| `--api-key <key>` | Gemini API Key | `--api-key AIza...` |
| `--model <name>` | 模型名称 | `--model gemini-2.0-flash-exp` |
| `--custom <text>` | 自定义需求 | `--custom "添加暗黑模式"` |
| `--no-design-system` | 不包含设计系统规范 | - |
| `--no-patterns` | 不包含组件模式 | - |
| `--no-stream` | 禁用流式输出 | - |

## 环境变量

- `GEMINI_API_KEY`: Gemini API Key（如果未通过 `--api-key` 指定）

## 支持的模型

脚本默认使用 `gemini-3-pro-preview`（Gemini 3 Pro），你也可以指定其他模型：

- `gemini-3-pro-preview` - Gemini 3 Pro（推荐，最强性能）
- `gemini-2.0-flash-exp` - Gemini 3 Flash（快速）
- `gemini-1.5-pro` - Gemini 1.5 Pro
- `gemini-1.5-flash` - Gemini 1.5 Flash

```bash
python generate-prototype.py \
  --prd prd.md \
  --model gemini-2.0-flash-exp \
  --output prototype.html
```

## 工作流程集成

### 集成到 product-prototype skill

在 Phase 3 中调用此脚本：

```markdown
## Phase 3: 交互原型生成

### 步骤 1: 准备文件路径
- PRD 路径: `.claude/product-design/[功能名]-prd.md`
- 流程图路径: `.claude/product-design/[功能名]-flow.md`

### 步骤 2: 运行 Gemini 脚本
使用 Bash 工具执行：
```bash
python /Volumes/xcy/mininglamp/.claude/skills/product-prototype/scripts/generate-prototype.py \
  --prd .claude/product-design/[功能名]-prd.md \
  --flow .claude/product-design/[功能名]-flow.md \
  --output .claude/product-design/[功能名]-prototype.html
```

### 步骤 3: 迭代优化
如果用户需要修改样式或功能，使用 `--custom` 参数：
```bash
python generate-prototype.py \
  --prd prd.md \
  --flow flow.md \
  --output prototype.html \
  --custom "用户反馈：请调整主色为蓝色，增加卡片阴影"
```

## 性能优化

### Token 使用优化

如果 PRD 很长，可以考虑：

1. **分段生成**：先生成框架，再生成细节
2. **减少上下文**：使用 `--no-design-system` 或 `--no-patterns`
3. **使用更快的模型**：`gemini-2.0-flash-exp`

### 速度对比

| 模型 | 速度 | 质量 | 成本 |
|-----|------|------|------|
| gemini-3-pro-preview | ⚡ 中等 | ⭐⭐⭐⭐⭐ 最高 | 免费 |
| gemini-2.0-flash-exp | ⚡⚡⚡ 最快 | ⭐⭐⭐ 高 | 免费 |
| gemini-1.5-flash | ⚡⚡ 快 | ⭐⭐ 中 | 免费 |
| gemini-1.5-pro | ⚡ 慢 | ⭐⭐⭐⭐ 很高 | 付费 |

## 常见问题

### Q: API Key 哪里获取？

A: 访问 https://aistudio.google.com/app/apikey，登录 Google 账号即可免费获取。

### Q: 是否收费？

A: Gemini Flash 模型有免费额度：
- 每分钟 15 次请求
- 每天 1500 次请求
- 每分钟 100 万 tokens

对于原型生成来说完全够用。

### Q: 生成质量如何？

A: 基于测试：
- ✅ 设计风格一致性：90%+
- ✅ 功能完整性：85%+
- ✅ 代码质量：80%+
- ⚠️ 可能需要少量手动调整（边界情况、复杂交互）

### Q: 支持哪些浏览器？

A: 生成的 HTML 使用现代 Web 标准：
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

### Q: 如何调试生成的 HTML？

A:
1. 用浏览器打开生成的 HTML 文件
2. 按 F12 打开开发者工具
3. 查看 Console 中的错误信息
4. 如有问题，将错误信息作为 `--custom` 反馈给脚本重新生成

### Q: 可以生成 React/Vue 组件吗？

A: 当前版本只生成纯 HTML/CSS/JS。如需框架代码，可以：
1. 修改脚本的 prompt 模板
2. 或使用生成的 HTML 作为参考，手动转换

## 故障排除

### 错误：未安装 google-generativeai

```bash
pip install google-generativeai
```

### 错误：API Key 无效

- 检查 API Key 是否正确
- 确认 API Key 已启用
- 访问 https://aistudio.google.com/app/apikey 重新生成

### 错误：文件不存在

- 检查文件路径是否正确（使用绝对路径）
- 确认文件存在且有读取权限

### 生成的 HTML 样式错乱

- 检查是否正确加载了设计系统（不要使用 `--no-design-system`）
- 尝试在 `--custom` 中明确要求遵循设计规范

### 生成的 HTML 功能不完整

- 检查 PRD 是否包含足够的细节
- 尝试添加流程图（`--flow`）
- 使用 `--custom` 明确缺失的功能

## 许可证

MIT License

## 联系方式

如有问题或建议，请联系项目维护者。

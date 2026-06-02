---
name: product-prototype-v3
description: This skill should be used when the user asks to "create product prototype", "design product flow", "create PRD", "build interactive prototype", "prototype review", "PRD viewer", "评审原型", "产品设计全流程", or mentions creating flowcharts, product requirement documents, interactive prototypes, or PRD+prototype review sessions. Generates PRD + interactive HTML prototype + dual-pane review viewer with bidirectional sync and annotation system.
version: 3.0.0
---

# 产品原型全流程 Skill v3

生成 PRD + 交互原型 + 双面板评审查看器。查看器支持 PRD 与原型双向同步、批注评审、一键导出修改意见。

## 工作流程

```
Phase 0: 竞品调研（可选，仅用户明确要求时执行）
    ↓
Phase 1: 流程图设计（Mermaid）
    ↓
Phase 2: PRD 文档（带 data-section 标识）
    ↓
Phase 2.5: 覆盖验证（PRD ↔ 原型覆盖检查）
    ↓
Phase 3: 原型 HTML + 查看器 HTML
    ↓
Phase 3.5: 评审批注（用户在查看器中标注，Claude 修改）
    ↓
Phase 4: 总结交付
```

**关键原则：**
- 保持对话上下文连贯，整个流程在同一对话中完成
- 每阶段确认后再推进，支持随时回溯修改
- PRD 的 `data-section` 值必须与原型的 `data-page` 值一一对应
- 文档三位一体：流程图、PRD、原型保持一致，任何修改都同步更新
- 竞品调研不在默认流程中，只在用户明确要求时执行

---

## Phase 0: 竞品调研（可选）

仅当用户明确要求时执行。

### 步骤

1. **需求理解**（多轮对话）：
   - 本次要实现什么具体功能？
   - 所属产品类型和用户群体？
   - 关键特性和交互要求？
   - 已知参考产品？

2. **竞品筛选**：核心竞品 60-70%（3-4 个）+ 相关竞品 20-30%（1-2 个）+ 跨品类参考 0-10%（0-1 个）

3. **聚焦搜索**：使用 WebSearch 按功能搜索，非整体产品对比。关键词聚焦：`[功能名] + best implementation`、`how [产品] handles [功能]`

4. **信息抓取**：WebFetch 访问功能演示页，收集交互流程、界面设计、核心特性、用户评价

5. **对比分析**：功能实现对比、用户体验对比、差异化机会

6. **生成报告**：保存到 `/Volumes/xcy/mininglamp/prd/[功能名]/[功能名]-competitor-research.md`

完成后标记 Phase 0 completed，进入 Phase 1。

---

## Phase 1: 流程图设计

### 步骤

1. 加载 `product-flow-diagram` skill 规范

2. **需求理解**（多轮对话，不急于绘图）：
   - 功能主要目标和典型使用场景？
   - 关键操作步骤（3-7 个核心步骤）？
   - 需要处理的决策点和异常？
   - 是否涉及数据存储或外部系统？

3. **绘制 Mermaid 流程图**：严格遵循 product-flow-diagram skill 规范。质量检查：每个分支有出口、决策条件标注清晰、节点命名 < 10 字、不超过 20 个节点。

4. **用户确认** → 迭代 → 保存到 `/Volumes/xcy/mininglamp/prd/[功能名]/[功能名]-flow.md`

---

## Phase 2: PRD 文档

### 步骤

1. 读取 `references/prd-template.md` 了解 PRD 结构

2. 从 Phase 1 流程图提取功能模块、用户流程、数据处理、异常场景

3. 整合对话中的产品目标、用户场景、业务规则

4. **生成 PRD，每个功能章节必须带 section 标识**：

   ```markdown
   <!-- data-section="overview" -->
   ## 1. 总览仪表盘

   <!-- data-section="task-management" -->
   ## 2. 任务管理
   ```

   section-key 规则：小写英文 + 连字符。这些标识用于查看器同步。

5. **每个功能章节必须包含边界情况子章节**：

   ```markdown
   <!-- data-section="task-management" -->
   ## 2. 任务管理

   ### 2.1 正常流程
   [功能说明、交互规则...]

   <!-- data-section="task-management-empty" -->
   ### 2.2 空状态
   [无任务时的展示：空插图 + 引导文案 + 创建按钮]

   <!-- data-section="task-management-error" -->
   ### 2.3 错误处理
   [网络异常、权限不足等场景的提示和处理方式]

   <!-- data-section="task-management-loading" -->
   ### 2.4 加载状态
   [骨架屏或加载指示器的展示]
   ```

   每个边界状态有独立的 `data-section` key（主 key + 后缀），用于查看器同步。
   常见边界类型：空状态、加载中、错误/失败、权限不足、数据溢出、确认弹窗。
   不是每个功能都需要所有类型——根据实际场景选择。

6. **PRD 写作规范**：
   - 使用面向需求的产品语言，不写技术实现细节
   - 状态名称用面向用户的展示文案，不用技术代码值
   - 流程图嵌入对应功能模块章节
   - 原型列在 Phase 2 阶段暂写"待补充"

6. 用户确认 → 保存到 `/Volumes/xcy/mininglamp/prd/[功能名]/[功能名]-prd.md`

---

## Phase 2.5: 覆盖验证

**在生成原型之前，必须执行此检查。**

### 步骤

1. 从 PRD 提取所有 `data-section` 标识的功能模块
2. 列出原型计划包含的所有页面/视图
3. 生成覆盖矩阵（含边界状态）：

| PRD 章节 | data-section | 原型页面 | 状态 |
|---------|-------------|---------|------|
| 总览 | overview | 总览页 | OK |
| 任务管理 | task-management | 任务页 | OK |
| 任务-空状态 | task-management-empty | 任务空视图 | OK |
| 任务-错误 | task-management-error | 任务错误视图 | OK |
| 用户设置 | user-settings | - | 缺失 |

4. 如有缺失，**停止并向用户确认**：
   - PRD 有但原型不打算实现 → 在 PRD 标注"不在原型范围"
   - 原型有但 PRD 未描述 → 补充 PRD 章节

5. 全部通过后进入 Phase 3

---

## Phase 3: 原型 + 查看器

### 步骤

#### 3.1 生成原型 HTML

1. 读取源文档：PRD、流程图、`references/design-system.md`、`references/prototype-patterns.md`

2. 生成单文件 HTML 原型，**新增要求**：
   - 每个可导航元素添加 `data-page="section-key"` 属性
   - `data-page` 值必须与 PRD 的 `data-section` 值一一对应
   - **边界状态**：每个页面的边界情况也要有对应视图，使用 `data-page="section-key-suffix"` 标识（如 `data-page="tasks-empty"`、`data-page="tasks-error"`）
   - 在原型中添加一个浮动的「场景切换条」，让用户可以在正常/空/错误/加载等状态间手动切换
   - 严格遵循设计系统的 CSS 变量和组件样式
   - 响应式设计，完整交互逻辑，模拟真实数据

3. 保存原型到 `/Volumes/xcy/mininglamp/prd/[功能名]/[功能名]-prototype.html`

#### 3.2 生成 SECTION_MAP

基于原型的导航结构，生成映射配置。参考 `examples/sample-section-map.js`：

```js
const SECTION_MAP = {
  overview: { click: '[data-page="overview"]' },
  'task-management':       { click: '[data-page="task-management"]' },
  'task-management-empty': { click: '[data-page="task-management-empty"]' },
  'task-management-error': { click: '[data-page="task-management-error"]' },
};

const SECTION_LABELS = {
  overview: '总览',
  'task-management': '任务管理',
  'task-management-empty': '任务管理 - 空状态',
  'task-management-error': '任务管理 - 错误处理',
};
```

#### 3.3 生成查看器 HTML

1. 读取 `references/viewer-template.html`
2. 将 PRD markdown 转为 HTML，每个章节包裹在 `<div class="prd-section" data-section="KEY">` 中。使用查看器的 CSS 类：
   - `.prd-section` 章节容器
   - `.prd-indicator` 左侧高亮条
   - `.sec-num` 编号圆圈
   - `.prd-table th/td` 表格
   - `.prd-callout` / `.prd-callout.warn` 提示框
   - `.tag-p0/.tag-p1/.tag-p2` 优先级标签
3. 替换模板占位符：`__SECTION_MAP__`、`__SECTION_LABELS__`、`__PRD_CONTENT__`、`__NAV_DOTS__`、`__VIEWER_TITLE__`、`__PRD_VERSION__`
4. 保存查看器到 `/Volumes/xcy/mininglamp/prd/[功能名]/[功能名]-viewer.html`

#### 3.4 启动并打开

```bash
cd /Volumes/xcy/mininglamp/prd/[功能名] && python3 -m http.server 3001 &
open "http://localhost:3001/[功能名]-viewer.html?proto=[功能名]-prototype.html"
```

告知用户查看器已打开，可以体验双向同步效果。

---

## Phase 3.5: 评审批注

### 目标

用户在查看器中进行评审，添加批注，导出修改意见，Claude 根据意见修改 PRD 和原型。

### 步骤

1. 指导用户使用查看器的批注功能（详见 `references/viewer-guide.md`）：
   - 点击「评论」按钮进入批注模式
   - 点击原型元素 → 添加原型意见
   - 拖拽框选区域 → 添加区域意见
   - 点击 PRD 段落 → 添加 PRD 意见
   - 完成后点击「复制全部」

2. 用户粘贴导出的评审意见 markdown

3. Claude 解析意见：
   - 原型意见：根据 CSS 选择器定位原型 HTML 中的元素，修改样式/布局/交互
   - PRD 意见：根据章节名和原文摘录定位 PRD 中的段落，修改描述
   - 空白区域意见：根据坐标和上下文，在对应位置新增组件
   - **同步检查**：原型功能变更同步更新 PRD，PRD 描述变更确认原型是否需要调整

4. 修改完成后重新生成查看器（更新 PRD 内容和 SECTION_MAP）

5. 用户刷新查看器验证修改

6. 循环直到用户满意

---

## Phase 4: 总结交付

### 输出清单

```
产品原型创建完成！

输出文件：
0. 竞品调研报告：[功能名]-competitor-research.md（如果执行了 Phase 0）
1. 流程图：[功能名]-flow.md
2. PRD 文档：[功能名]-prd.md
3. 交互原型：[功能名]-prototype.html
4. 评审查看器：[功能名]-viewer.html
5. 设计说明：[功能名]-design-notes.md

所有文件位于：/Volumes/xcy/mininglamp/prd/[功能名]/
```

---

## 特殊场景

### 仅需某个阶段

```
"只做竞品调研" → 仅 Phase 0
"只画流程图" → 仅 Phase 1
"只写 PRD" → Phase 2（需先有流程图或从对话中提取）
"把 PRD 做成原型" → Phase 3（需先有 PRD）
"帮我做评审查看器" → Phase 3.3-3.4（需要现有原型 + PRD）
```

### 回溯修改

任何阶段都可以回到前面：
- Phase 3.5 中用户通过批注发现流程图有误 → 修改 Phase 1 → 更新 Phase 2 → 更新 Phase 3
- 确保三者保持一致

### 已有原型需要查看器

如果用户已经有了 HTML 原型和 PRD，可以直接从 Phase 3.2 开始：
1. 读取现有原型 HTML，分析导航结构
2. 生成 SECTION_MAP
3. 读取现有 PRD，转换为查看器 HTML 内容
4. 生成查看器

---

## 质量标准

### 流程图
- 覆盖所有主要流程和异常
- 遵循 product-flow-diagram skill 规范

### PRD
- 每个功能章节有 `data-section` 标识
- 使用产品语言，不含技术实现细节
- 包含流程图引用

### 原型
- 每个可导航元素有 `data-page` 属性
- 遵循 design-system.md 设计规范
- 响应式设计，流畅交互

### 覆盖验证
- PRD 章节数 = 原型页面数，无缺失

### 查看器
- 双向同步正常工作
- 批注系统可用（点击/框选/PRD 批注）
- 导出格式完整可用

---

## 快速开始

当用户提到以下关键词时激活：
- "创建产品原型" / "设计产品流程图" / "写产品 PRD" / "做交互原型" / "产品设计全流程"
- "竞品调研" / "竞品分析"
- "评审原型" / "PRD 查看器" / "创建查看器"

**激活后：**
1. 判断用户需要哪个阶段
2. 创建 TodoWrite 追踪进度
3. 开始执行对应 Phase

**默认流程**：从 Phase 1 开始（跳过竞品调研），用户有明确方向时不需要 Phase 0。

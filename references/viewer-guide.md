# 双面板查看器指南

## 1. 架构

```
┌─ 顶部工具栏 ──────────────────────────────────┐
│ [Logo] [URL输入] [评论] [视口] [分屏/原型/PRD] │
├────────────────┬──┬────────────────────────────┤
│   左侧面板      │分│     右侧面板               │
│   Prototype     │隔│     PRD Document           │
│   (iframe)      │条│     (scrollable)           │
│                 │  │                            │
│   scale(适配)    │拖│   IntersectionObserver     │
│   designWidth   │拽│   检测当前可见章节          │
│                 │  │                            │
│   ← postMsg ──────→ PRD scroll ───→            │
│   ← click inject ← section activate            │
└─────────────────┴──┴───────────────────────────┘
```

- 左侧 iframe 按 `designWidth`(1440/1280/1024px) 渲染，用 `transform: scale()` 缩放到面板宽度
- 右侧 PRD 内容可滚动，每个章节用 `<div class="prd-section" data-section="KEY">` 包裹
- 默认 65:35 分屏比例，可拖拽分隔条调整（25%-80%）
- 三种视图模式：分屏、原型独占、PRD 独占

## 2. 同步协议

### 2.1 PRD → 原型

`IntersectionObserver` 监听 PRD section 进入视口（threshold > 0.3）：
1. 检测到 `data-section="tasks"` 进入视口
2. 查找 `SECTION_MAP.tasks` → `{ click: '[data-page="tasks"]' }`
3. 通过 `iframe.contentDocument.querySelector(selector).click()` 执行

### 2.2 原型 → PRD

iframe 加载后注入 click 监听器（同源 `contentDocument` 访问）：
1. 遍历 `SECTION_MAP` 所有映射的选择器
2. 为每个匹配元素添加 `click` 事件监听
3. 用户点击时回调 → `prdSection.scrollIntoView()`

### 2.3 SECTION_MAP 格式

```js
const SECTION_MAP = {
  sectionKey: { click: 'CSS selector' },       // 点击导航
  sectionKey: { scroll: 'CSS selector' },      // 滚动到元素
  sectionKey: { click: 's1', scroll: 's2' },   // 先点击再滚动
};

const SECTION_LABELS = {
  sectionKey: '显示名称',
};
```

**sectionKey 命名规则**：小写英文 + 连字符，与 PRD 的 `data-section` 值一致。

## 3. 原型 HTML 要求

为了支持双向同步，原型 HTML 中的可导航元素必须包含 `data-page` 属性：

```html
<!-- 侧边栏导航示例 -->
<button class="nav-item" data-page="overview">总览</button>
<button class="nav-item" data-page="tasks">任务</button>

<!-- 标签页导航示例 -->
<div class="tab" data-page="tab-basic">基本信息</div>
<div class="tab" data-page="tab-advanced">高级设置</div>
```

`data-page` 值必须与 PRD 中的 `data-section` 值一一对应。

## 4. 批注系统

### 4.1 点击批注（原型）

1. 进入批注模式（topbar「评论」按钮）
2. 点击原型中任意元素
3. 系统通过 `iframe.contentDocument.elementFromPoint()` 定位元素
4. 自动生成 CSS 选择器路径，捕获 `outerHTML` 和 `textContent`
5. 弹出输入框写评论 → 提交

### 4.2 区域选择（原型）

1. 拖拽选择矩形区域
2. 系统采样区域内多个点，找到所有元素
3. 计算公共祖先元素 (`findCommonAncestor`)
4. 如果祖先是 body/html 等顶层元素 → 标记为「空白区域」

### 4.3 PRD 批注

1. 批注模式下，点击右侧 PRD 中的段落/列表/表格
2. 系统捕获被点击元素的文本内容和所在章节
3. 蓝色左边框标记被批注段落

### 4.4 评论管理

- 评论面板右侧滑出，列出所有评论
- 每条评论显示：编号、类型标签（原型/区域/PRD/空白区域）、选择器、评论内容
- 单条复制 / 全部复制 / 删除 / 清空

## 5. 导出格式

「复制全部」生成的 Markdown 结构：

```markdown
# 原型评审意见

> **原型文件**: /path/to/prototype.html
> **评审时间**: 2026-04-21 15:30
> **原型意见**: N 条 / **PRD意见**: M 条

---

## 一、原型修改意见

### 意见 #1
- **CSS选择器**: `aside.sidebar > nav > button.nav__item[data-page="tasks"]`
- **元素文本**: "任务"
- **元素HTML**:
\`\`\`html
<button class="nav__item" data-page="tasks">任务</button>
\`\`\`
- **对应PRD章节**: 任务管理
- **评审意见**: 颜色太浅，不够醒目

### 意见 #2 [空白区域]
- **位置**: 空白区域，坐标 (200, 400) → (800, 600)
- **说明**: 此区域当前没有具体组件
- **评审意见**: 这里应该放任务统计图表

---

## 二、PRD 修改意见

### 意见 #3 [PRD]
- **所在章节**: 任务管理
- **原文摘录**: "任务页面展示所有实例正在执行的任务..."
- **修改意见**: 应该增加任务筛选条件的说明

---

## 修改要求

请根据以上评审意见，**同时修改以下文件**：

1. **原型 HTML** - 根据 CSS 选择器定位元素修改
2. **PRD 文档** - 根据章节和原文摘录定位修改
3. **一致性检查** - 原型与 PRD 保持同步
```

## 6. 本地服务器

iframe 的双向同步依赖同源访问，需要本地 HTTP 服务器：

```bash
cd [项目输出目录] && python3 -m http.server 3001
```

查看器通过 `?proto=filename.html` URL 参数自动加载原型。

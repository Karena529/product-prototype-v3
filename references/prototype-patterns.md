# 原型组件模式

> 基于 DIEEPMINER 产品的常用组件和模式

## 布局模式

### 1. 侧边栏 + 主内容布局

这是产品的核心布局模式,适用于需要导航和主要工作区的场景。

```html
<body>
  <aside class="sidebar">
    <!-- 侧边栏内容 -->
  </aside>
  <main class="main-content">
    <!-- 主内容区 -->
  </main>
</body>
```

```css
body {
  display: flex;
  height: 100vh;
  overflow: hidden;
}

.sidebar {
  width: 240px;
  background: var(--bg-sidebar);
  border-right: 1px solid var(--border);
}

.main-content {
  flex: 1;
  background: var(--bg-content);
  overflow: hidden;
}
```

### 2. 固定底部输入区

适用于聊天、任务输入等需要持久输入框的场景。

```html
<main class="main-content">
  <div class="content-scroll">
    <!-- 可滚动内容 -->
  </div>

  <div class="input-section">
    <!-- 固定底部输入 -->
  </div>
</main>
```

```css
.input-section {
  position: absolute;
  bottom: 0;
  left: 240px; /* 侧边栏宽度 */
  right: 0;
  background: var(--white);
  border-top: 1px solid var(--border);
  padding: 16px 60px 24px;
}
```

## 组件模式

### 1. Logo 区域

```html
<div class="sidebar-header">
  <div class="logo">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
      <circle cx="12" cy="12" r="10" fill="#6366F1"/>
      <path d="M12 8L15 12L12 16L9 12L12 8Z" fill="white"/>
    </svg>
    <span class="logo-text">产品名称</span>
  </div>
  <button class="menu-toggle">
    <svg width="20" height="20" viewBox="0 0 20 20" fill="currentColor">
      <rect x="3" y="5" width="14" height="2" rx="1"/>
      <rect x="3" y="9" width="14" height="2" rx="1"/>
      <rect x="3" y="13" width="14" height="2" rx="1"/>
    </svg>
  </button>
</div>
```

### 2. 操作按钮组

```html
<div class="action-buttons">
  <button class="action-btn active">执行新任务</button>
  <button class="action-btn">执行任务模板</button>
</div>
```

使用场景：
- 模式切换
- 视图切换
- 操作类型选择

### 3. 标签页导航

```html
<div class="category-tabs">
  <button class="tab-item active">全部</button>
  <button class="tab-item">分类1</button>
  <button class="tab-item">分类2</button>
  <button class="tab-item">分类3</button>

  <!-- 右侧操作区 -->
  <div class="tab-right">
    <svg width="16" height="16"><!-- 图标 --></svg>
    <span class="toggle-text">操作文字</span>
    <label class="toggle-switch">
      <input type="checkbox">
      <span class="slider"></span>
    </label>
  </div>
</div>
```

### 4. 卡片网格

```html
<div class="cards-grid">
  <!-- 卡片 1 -->
  <div class="platform-card">
    <div class="card-header">
      <div class="platform-icon amazon">
        <svg width="20" height="20"><!-- 图标 --></svg>
      </div>
      <span class="platform-name">卡片标题</span>
      <label class="toggle-switch">
        <input type="checkbox">
        <span class="slider"></span>
      </label>
    </div>
    <div class="card-tags">
      <span class="tag tag-primary">标签1</span>
      <span class="tag tag-primary">标签2</span>
      <span class="tag">标签3</span>
    </div>
    <div class="card-description">
      <ul>
        <li>功能描述1</li>
        <li>功能描述2</li>
        <li>功能描述3</li>
      </ul>
    </div>
  </div>

  <!-- 更多卡片... -->
</div>
```

```css
.cards-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  padding: 24px 60px;
}

@media (max-width: 1024px) {
  .cards-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .cards-grid {
    grid-template-columns: 1fr;
  }
}
```

### 5. 聊天历史列表

```html
<div class="chat-history">
  <div class="chat-item">
    <div class="chat-title">标题内容...</div>
    <div class="chat-time">16:00</div>
    <div class="chat-preview">预览内容...</div>
  </div>
  <!-- 更多项... -->
</div>
```

使用场景：
- 历史记录
- 消息列表
- 文档列表

### 6. 搜索框

```html
<div class="search-box">
  <input type="text" placeholder="搜索..." />
  <svg width="16" height="16" class="search-icon">
    <circle cx="7" cy="7" r="5" stroke="currentColor" fill="none" stroke-width="2"/>
    <path d="M11 11l3 3" stroke="currentColor" stroke-width="2"/>
  </svg>
</div>
```

```css
.search-box {
  position: relative;
}

.search-box input {
  width: 100%;
  padding: 8px 36px 8px 12px;
  border: 1px solid var(--border);
  border-radius: 6px;
  background: var(--white);
}

.search-icon {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--text-tertiary);
}
```

### 7. 用户信息卡片

```html
<div class="user-info">
  <div class="user-avatar">
    <svg width="32" height="32" viewBox="0 0 32 32" fill="#6366F1">
      <circle cx="16" cy="16" r="16"/>
      <circle cx="16" cy="12" r="5" fill="white"/>
      <path d="M6 26c0-5.5 4.5-10 10-10s10 4.5 10 10" fill="white"/>
    </svg>
  </div>
  <div class="user-details">
    <div class="user-name">用户名</div>
    <div class="user-email">user@email.com</div>
  </div>
</div>
```

### 8. 选中标签列表

```html
<div class="selected-tags">
  <button class="expand-btn">
    <svg width="16" height="16"><!-- 展开图标 --></svg>
  </button>
  <span class="tag-label">已选代理：</span>

  <!-- 不可关闭标签 -->
  <span class="selected-tag">
    <svg width="16" height="16"><!-- 图标 --></svg>
    标签名称
  </span>

  <!-- 可关闭标签 -->
  <span class="selected-tag closable">
    <svg width="16" height="16"><!-- 图标 --></svg>
    标签名称
    <button class="close-tag">×</button>
  </span>
</div>
```

### 9. 复合输入框

```html
<div class="input-container">
  <!-- 附加功能按钮 -->
  <button class="input-btn">
    <svg width="20" height="20"><!-- 图标 --></svg>
  </button>

  <button class="input-btn mention-btn">
    <svg width="20" height="20"><!-- 图标 --></svg>
    <div class="agent-mention">@你想使用的Agent</div>
  </button>

  <!-- 主输入框 -->
  <input type="text" class="main-input" placeholder="分配一个任务..." />

  <!-- 模式选择 -->
  <button class="input-btn collaborate">
    <svg width="20" height="20"><!-- 图标 --></svg>
    协作模式
    <svg width="12" height="12"><!-- 下拉箭头 --></svg>
  </button>

  <!-- 发送按钮 -->
  <button class="send-btn">
    <svg width="20" height="20" fill="white">
      <path d="M3 10l14-7-7 14-2-7-5-0z"/>
    </svg>
  </button>
</div>
```

## 交互模式

### 1. 悬停提示（Tooltip）

```html
<button class="mention-btn">
  <svg><!-- 图标 --></svg>
  <div class="agent-mention">提示文字</div>
</button>
```

```css
.agent-mention {
  position: absolute;
  bottom: calc(100% + 8px);
  left: 50%;
  transform: translateX(-50%);
  background: var(--gray-900);
  color: var(--white);
  padding: 4px 10px;
  border-radius: 6px;
  font-size: 12px;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.2s, visibility 0.2s;
  white-space: nowrap;
}

.mention-btn:hover .agent-mention {
  opacity: 1;
  visibility: visible;
}

/* 小箭头 */
.agent-mention::after {
  content: '';
  position: absolute;
  bottom: -4px;
  left: 50%;
  transform: translateX(-50%) rotate(45deg);
  width: 8px;
  height: 8px;
  background: var(--gray-900);
}
```

### 2. 列表项悬停

```css
.list-item {
  padding: 12px;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.2s;
}

.list-item:hover {
  background: var(--bg-hover);
}
```

### 3. 卡片悬停

```css
.card {
  border: 1px solid var(--border);
  transition: all 0.2s;
}

.card:hover {
  box-shadow: var(--shadow-card);
  border-color: var(--border-hover);
}
```

### 4. 按钮悬停

```css
/* 主按钮 */
.btn-primary:hover {
  background: var(--primary-hover);
}

/* 次要按钮 */
.btn-secondary:hover {
  background: var(--bg-hover);
}

/* 图标按钮 */
.icon-btn:hover {
  background: var(--gray-300);
}
```

## 图标使用规范

### 1. 内联 SVG

优先使用内联 SVG,便于控制颜色和尺寸:

```html
<svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
  <path d="..."/>
</svg>
```

### 2. 常用图标

#### 搜索图标

```html
<svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
  <circle cx="7" cy="7" r="5" stroke="currentColor" fill="none" stroke-width="2"/>
  <path d="M11 11l3 3" stroke="currentColor" stroke-width="2"/>
</svg>
```

#### 箭头图标

```html
<!-- 右箭头 -->
<svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
  <path d="M6 4l4 4-4 4"/>
</svg>

<!-- 下箭头 -->
<svg width="12" height="12" viewBox="0 0 12 12" fill="currentColor">
  <path d="M3 5l3 3 3-3"/>
</svg>
```

#### 加号图标

```html
<svg width="20" height="20" viewBox="0 0 20 20" fill="currentColor">
  <path d="M10 4v12M4 10h12" stroke="currentColor" stroke-width="2"/>
</svg>
```

#### 发送图标

```html
<svg width="20" height="20" viewBox="0 0 20 20" fill="white">
  <path d="M3 10l14-7-7 14-2-7-5-0z"/>
</svg>
```

#### 菜单图标

```html
<svg width="20" height="20" viewBox="0 0 20 20" fill="currentColor">
  <rect x="3" y="5" width="14" height="2" rx="1"/>
  <rect x="3" y="9" width="14" height="2" rx="1"/>
  <rect x="3" y="13" width="14" height="2" rx="1"/>
</svg>
```

### 3. 平台图标占位

使用圆形作为平台图标的占位符:

```html
<svg width="20" height="20" viewBox="0 0 20 20" fill="white">
  <circle cx="10" cy="10" r="8"/>
</svg>
```

不同平台使用不同的背景色（在父元素设置）。

## 响应式模式

### 断点定义

```css
/* 移动端 */
@media (max-width: 767px) {
  .sidebar {
    display: none; /* 或转为抽屉 */
  }

  .cards-grid {
    grid-template-columns: 1fr;
    padding: 16px;
  }

  .input-section {
    left: 0;
    padding: 12px 16px;
  }
}

/* 平板 */
@media (min-width: 768px) and (max-width: 1023px) {
  .cards-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* 桌面端 */
@media (min-width: 1024px) {
  .cards-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
```

### 移动端抽屉式侧边栏

```html
<body>
  <div class="overlay"></div>
  <aside class="sidebar mobile">
    <!-- 侧边栏内容 -->
  </aside>
  <main class="main-content">
    <!-- 主内容 -->
  </main>
</body>
```

```css
@media (max-width: 767px) {
  .overlay {
    display: none;
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.5);
    z-index: 998;
  }

  .sidebar.mobile {
    position: fixed;
    left: -240px;
    top: 0;
    bottom: 0;
    z-index: 999;
    transition: left 0.3s;
  }

  .sidebar.mobile.open {
    left: 0;
  }

  .sidebar.mobile.open ~ .overlay {
    display: block;
  }
}
```

## 状态样式

### 1. 激活状态

```css
/* 按钮激活 */
.action-btn.active {
  background: var(--primary);
  color: var(--white);
}

/* 标签页激活 */
.tab-item.active {
  color: var(--primary);
  font-weight: var(--font-medium);
}

.tab-item.active::after {
  content: '';
  position: absolute;
  bottom: -17px;
  left: 0;
  right: 0;
  height: 2px;
  background: var(--primary);
}
```

### 2. 禁用状态

```css
.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
```

### 3. 加载状态

```html
<button class="btn-primary loading">
  <span class="spinner"></span>
  加载中...
</button>
```

```css
.spinner {
  display: inline-block;
  width: 14px;
  height: 14px;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}
```

## 空状态模式

```html
<div class="empty-state">
  <svg width="64" height="64" class="empty-icon">
    <!-- 空状态图标 -->
  </svg>
  <h3 class="empty-title">暂无数据</h3>
  <p class="empty-description">点击上方按钮开始创建</p>
  <button class="btn-primary">创建第一个项目</button>
</div>
```

```css
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  text-align: center;
}

.empty-icon {
  color: var(--text-tertiary);
  margin-bottom: 16px;
}

.empty-title {
  font-size: 18px;
  color: var(--text-primary);
  margin-bottom: 8px;
}

.empty-description {
  font-size: 14px;
  color: var(--text-secondary);
  margin-bottom: 24px;
}
```

## 最佳实践

### 1. 组件复用

- 定义可复用的组件类
- 通过修饰类添加变体（如 `.btn-primary`, `.btn-secondary`）
- 避免重复样式代码

### 2. 语义化 HTML

- 使用恰当的 HTML 标签（`<nav>`, `<main>`, `<aside>`）
- 使用 `<button>` 而非 `<div>` 作为点击元素
- 添加必要的 `aria-*` 属性提升可访问性

### 3. 性能优化

- 使用 CSS 变量便于主题切换
- 避免深层嵌套选择器
- 使用 transform 和 opacity 做动画（GPU 加速）
- 懒加载长列表内容

### 4. 移动端友好

- 点击目标至少 44x44px
- 使用相对单位（rem, em）而非绝对单位（px）
- 测试不同视口尺寸
- 支持触摸手势

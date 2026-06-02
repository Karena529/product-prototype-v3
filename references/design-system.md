# 设计系统规范

> 基于 DIEEPMINER 产品风格的设计系统

## 概述

本设计系统提取自 DIEEPMINER 产品的实际设计规范,适用于生成与产品风格一致的交互原型。

## 设计变量（CSS Variables）

### 颜色系统

```css
:root {
  /* 品牌主色 */
  --primary: #6366F1;        /* 主要操作、选中状态 */
  --primary-hover: #5558E3;  /* 主色悬停 */

  /* 中性色阶 */
  --gray-50: #FAFAFA;        /* 页面背景 */
  --gray-100: #F9FAFB;       /* 输入框背景 */
  --gray-200: #F5F5F7;       /* 侧边栏背景 */
  --gray-300: #F3F4F6;       /* 卡片标签背景 */
  --gray-400: #E5E7EB;       /* 边框 */
  --gray-500: #D1D5DB;       /* 边框悬停、开关默认 */
  --gray-600: #9CA3AF;       /* 占位符、次要图标 */
  --gray-700: #6B7280;       /* 次要文本 */
  --gray-800: #4B5563;       /* 描述文本 */
  --gray-900: #1F2937;       /* 主要文本 */

  /* 纯色 */
  --white: #FFFFFF;
  --black: #000000;

  /* 语义色 */
  --success: #10B981;        /* 成功状态 */
  --warning: #F59E0B;        /* 警告 */
  --warning-light: #FEF3C7;  /* 警告浅色背景 */
  --warning-text: #D97706;   /* 警告文本 */
  --danger: #EF4444;         /* 错误、删除 */
  --orange: #F97316;         /* 卖家精灵、Shopee */
  --orange-dark: #FF6B00;    /* 淘宝 */

  /* 品牌色浅色背景 */
  --primary-light: #EEF2FF;  /* 标签背景 */

  /* 背景色 */
  --bg-page: #FAFAFA;        /* 页面背景 */
  --bg-sidebar: #F5F5F7;     /* 侧边栏背景 */
  --bg-content: #FFFFFF;     /* 内容区背景 */
  --bg-input: #F9FAFB;       /* 输入框背景 */
  --bg-hover: #E5E7EB;       /* 悬停背景 */

  /* 文本色 */
  --text-primary: #1F2937;
  --text-secondary: #6B7280;
  --text-tertiary: #9CA3AF;
  --text-inverse: #FFFFFF;
  --text-description: #4B5563;

  /* 边框色 */
  --border: #E5E7EB;
  --border-hover: #D1D5DB;
  --border-focus: #6366F1;
}
```

### 字体系统

```css
:root {
  /* 字体家族 - 苹果中文优化 */
  --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI',
               'PingFang SC', 'Hiragino Sans GB',
               'Microsoft YaHei', sans-serif;

  /* 字体大小 */
  --text-xs: 11px;    /* 聊天时间 */
  --text-sm: 12px;    /* 卡片内容、标签 */
  --text-base: 13px;  /* 输入框、聊天预览、标签文字 */
  --text-md: 14px;    /* 按钮、导航、主输入 */
  --text-lg: 15px;    /* 卡片标题 */
  --text-xl: 28px;    /* 欢迎标题 */

  /* 字重 */
  --font-light: 300;
  --font-normal: 400;
  --font-medium: 500;
  --font-semibold: 600;

  /* 行高 */
  --leading-tight: 1;
  --leading-normal: 1.6;
}
```

### 间距系统

```css
:root {
  /* 基础间距 */
  --spacing-1: 4px;
  --spacing-2: 6px;
  --spacing-3: 8px;
  --spacing-4: 10px;
  --spacing-5: 12px;
  --spacing-6: 14px;
  --spacing-7: 16px;
  --spacing-8: 20px;
  --spacing-9: 24px;
  --spacing-10: 40px;
  --spacing-11: 60px;

  /* 语义化间距 */
  --spacing-xs: 4px;
  --spacing-sm: 8px;
  --spacing-md: 12px;
  --spacing-lg: 16px;
  --spacing-xl: 20px;
  --spacing-2xl: 24px;
}
```

### 圆角系统

```css
:root {
  --radius-sm: 4px;    /* 小标签 */
  --radius-md: 6px;    /* 按钮、输入框 */
  --radius-lg: 8px;    /* 新建会话按钮、发送按钮 */
  --radius-xl: 12px;   /* 卡片、输入容器 */
  --radius-2xl: 16px;  /* 选中标签 */
  --radius-full: 24px; /* 操作按钮、完全圆角 */
  --radius-circle: 50%; /* 头像 */
}
```

### 阴影系统

```css
:root {
  /* 卡片悬停阴影 */
  --shadow-card: 0 4px 12px rgba(0, 0, 0, 0.08);
}
```

### 过渡系统

```css
:root {
  --transition-fast: 0.2s;
  --transition-base: 0.3s;

  --transition-all: all 0.2s;
}
```

## 组件样式规范

### 按钮组件

#### 主要按钮（激活状态）

```css
.btn-primary {
  padding: 10px 24px;
  background: var(--primary);
  color: var(--white);
  border: none;
  border-radius: var(--radius-full);
  font-size: var(--text-md);
  cursor: pointer;
  transition: var(--transition-all);
}

.btn-primary:hover {
  background: var(--primary-hover);
}
```

#### 次要按钮（默认状态）

```css
.btn-secondary {
  padding: 10px 24px;
  background: var(--gray-300);
  color: var(--text-secondary);
  border: none;
  border-radius: var(--radius-full);
  font-size: var(--text-md);
  cursor: pointer;
  transition: var(--transition-all);
}

.btn-secondary:hover {
  background: var(--bg-hover);
}
```

#### 新建会话按钮

```css
.new-chat-btn {
  padding: 10px 16px;
  background: transparent;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  font-size: var(--text-md);
  color: var(--text-primary);
  transition: var(--transition-all);
}

.new-chat-btn:hover {
  background: var(--white);
  border-color: var(--border-hover);
}
```

#### 发送按钮

```css
.send-btn {
  width: 36px;
  height: 36px;
  border: none;
  background: var(--primary);
  border-radius: var(--radius-lg);
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: var(--transition-all);
}

.send-btn:hover {
  background: var(--primary-hover);
}
```

### 表单组件

#### 输入框

```css
.form-input {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background: var(--white);
  font-size: var(--text-base);
  color: var(--text-primary);
  outline: none;
}

.form-input::placeholder {
  color: var(--text-tertiary);
}

.form-input:focus {
  border-color: var(--border-focus);
}
```

#### 主输入框（底部）

```css
.main-input {
  flex: 1;
  border: none;
  background: transparent;
  font-size: var(--text-md);
  color: var(--text-primary);
  outline: none;
}

.main-input::placeholder {
  color: var(--text-tertiary);
}
```

#### 输入容器

```css
.input-container {
  display: flex;
  align-items: center;
  gap: 12px;
  background: var(--bg-input);
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  padding: 12px 16px;
}
```

### 开关组件

```css
.toggle-switch {
  position: relative;
  display: inline-block;
  width: 40px;
  height: 22px;
}

.toggle-switch input {
  opacity: 0;
  width: 0;
  height: 0;
}

.slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: var(--gray-500);
  transition: var(--transition-base);
  border-radius: 22px;
}

.slider:before {
  position: absolute;
  content: "";
  height: 16px;
  width: 16px;
  left: 3px;
  bottom: 3px;
  background-color: white;
  transition: var(--transition-base);
  border-radius: 50%;
}

input:checked + .slider {
  background-color: var(--primary);
}

input:checked + .slider:before {
  transform: translateX(18px);
}
```

### 卡片组件

#### 平台卡片

```css
.platform-card {
  background: var(--white);
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  padding: 20px;
  transition: var(--transition-all);
}

.platform-card:hover {
  box-shadow: var(--shadow-card);
  border-color: var(--border-hover);
}
```

#### 卡片头部

```css
.card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
}
```

#### 平台图标

```css
.platform-icon {
  width: 32px;
  height: 32px;
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
}

/* 不同平台颜色 */
.platform-icon.amazon { background: var(--gray-900); }
.platform-icon.seller-sprite { background: var(--orange); }
.platform-icon.sif { background: var(--success); }
.platform-icon.lazada { background: var(--primary); }
.platform-icon.shopee { background: var(--orange); }
.platform-icon.taobao { background: var(--orange-dark); }
```

### 标签组件

#### 基础标签

```css
.tag {
  padding: 4px 10px;
  border-radius: var(--radius-sm);
  font-size: var(--text-sm);
  background: var(--gray-300);
  color: var(--text-secondary);
}
```

#### 品牌色标签

```css
.tag-primary {
  background: var(--primary-light);
  color: var(--primary);
}
```

#### 警告色标签

```css
.tag-warning {
  background: var(--warning-light);
  color: var(--warning-text);
}
```

#### 选中标签

```css
.selected-tag {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  background: var(--gray-300);
  border-radius: var(--radius-2xl);
  font-size: var(--text-base);
  color: var(--text-primary);
}

.selected-tag svg {
  width: 14px;
  height: 14px;
}
```

### 导航组件

#### 导航项

```css
.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  margin-bottom: 4px;
  text-decoration: none;
  color: var(--text-description);
  font-size: var(--text-md);
  border-radius: var(--radius-md);
  transition: var(--transition-all);
}

.nav-item:hover {
  background: var(--bg-hover);
  color: var(--text-primary);
}

.nav-item svg {
  width: 16px;
  height: 16px;
  opacity: 0.6;
}
```

#### 标签页

```css
.tab-item {
  padding: 8px 16px;
  border: none;
  background: transparent;
  font-size: var(--text-md);
  color: var(--text-secondary);
  cursor: pointer;
  position: relative;
  transition: color var(--transition-fast);
}

.tab-item:hover {
  color: var(--text-primary);
}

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

### 聊天历史组件

```css
.chat-item {
  padding: 12px;
  margin-bottom: 8px;
  cursor: pointer;
  border-radius: var(--radius-lg);
  transition: background var(--transition-fast);
}

.chat-item:hover {
  background: var(--bg-hover);
}

.chat-title {
  font-size: var(--text-base);
  color: var(--text-primary);
  font-weight: var(--font-medium);
  margin-bottom: 4px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.chat-time {
  font-size: var(--text-xs);
  color: var(--text-tertiary);
  margin-bottom: 4px;
}

.chat-preview {
  font-size: var(--text-sm);
  color: var(--text-secondary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
```

### 用户信息组件

```css
.user-info {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px;
}

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: var(--radius-circle);
  overflow: hidden;
}

.user-name {
  font-size: var(--text-base);
  font-weight: var(--font-medium);
  color: var(--text-primary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.user-email {
  font-size: var(--text-xs);
  color: var(--text-secondary);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
```

## 布局规范

### 侧边栏

```css
.sidebar {
  width: 240px;
  background: var(--bg-sidebar);
  display: flex;
  flex-direction: column;
  border-right: 1px solid var(--border);
}
```

### 主内容区

```css
.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: var(--bg-content);
  overflow: hidden;
}
```

### 卡片网格

```css
.cards-grid {
  flex: 1;
  overflow-y: auto;
  padding: 24px 60px 120px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  align-content: start;
}

/* 响应式 */
@media (max-width: 1024px) {
  .cards-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .cards-grid {
    grid-template-columns: 1fr;
    padding: 16px;
  }
}
```

## 滚动条样式

```css
/* 自定义滚动条 */
.scrollable::-webkit-scrollbar {
  width: 6px;
}

.scrollable::-webkit-scrollbar-track {
  background: transparent;
}

.scrollable::-webkit-scrollbar-thumb {
  background: var(--gray-500);
  border-radius: 3px;
}

.scrollable::-webkit-scrollbar-thumb:hover {
  background: var(--text-tertiary);
}
```

## 使用指南

### 1. 颜色使用原则

- **主色 (#6366F1)**: 用于主要操作按钮、选中状态、重要标识
- **中性灰**: 用于文本、边框、背景的层级区分
- **语义色**: 用于状态提示（成功、警告、错误）
- **平台色**: 用于平台图标的品牌识别

### 2. 间距规范

- 遵循 4px 基础网格
- 卡片内边距: 20px
- 侧边栏内边距: 12-16px
- 组件间距: 8-12px

### 3. 圆角规范

- 小组件（标签）: 4px
- 中型组件（按钮、输入框）: 6-8px
- 大型组件（卡片）: 12px
- 特殊组件（选中标签）: 16-24px 或完全圆角

### 4. 字体使用

- 优先使用系统字体（苹果中文优化）
- 主要文本: 13-14px
- 次要文本: 11-12px
- 标题: 15-28px
- 保持良好的行高（1.6）确保可读性

### 5. 交互反馈

- 所有可点击元素添加 `cursor: pointer`
- 悬停状态改变背景色或阴影
- 过渡时间统一 0.2s
- 开关切换使用 0.3s 过渡

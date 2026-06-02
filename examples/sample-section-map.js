// Example: OpenClaw 控制面板
// PRD section keys ↔ prototype navigation selectors

const SECTION_MAP = {
  // Normal pages
  overview:  { click: '[data-page="overview"]' },
  tasks:     { click: '[data-page="tasks"]' },
  projects:  { click: '[data-page="projects"]' },
  docs:      { click: '[data-page="docs"]' },
  memory:    { click: '[data-page="memory"]' },
  agents:    { click: '[data-page="agents"]' },
  team:      { click: '[data-page="team"]' },
  approvals: { click: '[data-page="approvals"]' },
  calendar:  { click: '[data-page="calendar"]' },
  settings:  { click: '[data-page="settings"]' },

  // Edge case states (suffix pattern: page-key + state)
  'tasks-empty':   { click: '[data-page="tasks-empty"]' },
  'tasks-error':   { click: '[data-page="tasks-error"]' },
  'tasks-loading': { click: '[data-page="tasks-loading"]' },
  'agents-empty':  { click: '[data-page="agents-empty"]' },
};

const SECTION_LABELS = {
  overview:  '总览',
  tasks:     '任务管理',
  projects:  '项目管理',
  docs:      '文档管理',
  memory:    '记忆',
  agents:    '智能体',
  team:      '协作网络',
  approvals: '审批',
  calendar:  '日历',
  settings:  '系统设置',

  'tasks-empty':   '任务 - 空状态',
  'tasks-error':   '任务 - 错误处理',
  'tasks-loading': '任务 - 加载中',
  'agents-empty':  '智能体 - 空状态',
};

// ---- Action types ----
// click:  Trigger a click on the element (e.g. nav button)
// scroll: Scroll the element into view (e.g. content section)
// Combine both for complex navigation:
//   { click: '[data-page="settings"]', scroll: '#theme-section' }

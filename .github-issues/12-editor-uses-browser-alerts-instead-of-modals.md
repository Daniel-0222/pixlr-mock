### 描述

编辑器中的 Export 按钮和部分菜单操作使用浏览器原生 alert/confirm 对话框，而不是应用内模态框。

### 复现步骤

1. 打开 Pixlr X 或 Pixlr E 编辑器
2. 点击顶部的 "Export" 按钮
3. 或者从 File 菜单中点击 "Export as PNG" / "Export as JPG"
4. 从 File 菜单中点击 "New Image"

### 期望行为

导出操作应该打开一个应用内的模态对话框，允许用户选择导出格式、质量等参数。"New Image" 操作应使用自定义确认对话框。在原始 pixlr.com 中，所有对话框都是应用内自定义的 UI 组件。

### 实际行为

- Export 按钮弹出浏览器原生 alert 对话框："Export functionality simulated..."
- "New Image" 使用浏览器原生 confirm 对话框
- 这些原生对话框与应用的深色主题视觉风格不一致

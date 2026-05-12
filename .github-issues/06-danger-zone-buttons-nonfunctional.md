### 描述

账户设置中"Danger Zone"标签页下的三个操作按钮（Export Data、Delete All、Delete Account）点击后均没有任何反应。

### 复现步骤

1. 登录后进入账户设置页面（/account/settings/）
2. 点击左侧的 "Danger Zone" 标签
3. 点击 "Export Data" 按钮
4. 点击 "Delete All" 按钮
5. 点击 "Delete Account" 按钮

### 期望行为

- "Export Data" 应该开始下载用户数据或显示导出进度
- "Delete All" 应该弹出确认对话框，确认后删除所有项目
- "Delete Account" 应该弹出确认对话框，确认后删除账户

### 实际行为

三个按钮点击后均没有任何反应，没有确认提示，没有执行操作，也没有错误信息。

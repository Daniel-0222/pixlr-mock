### 描述

账户设置中的通知偏好设置（Notifications 标签页）修改后不会被保存，刷新页面后所有开关恢复到默认状态。

### 复现步骤

1. 登录后进入账户设置页面（/account/settings/）
2. 点击左侧的 "Notifications" 标签
3. 修改任意通知开关（例如关闭 "Email Updates" 或打开 "Tips & Tutorials"）
4. 刷新页面
5. 再次查看 Notifications 标签页

### 期望行为

修改通知偏好后，设置应该被保存到服务器端。刷新页面后应该显示用户之前设置的状态。

### 实际行为

通知开关没有保存按钮，也没有自动保存机制。刷新页面后所有开关恢复到硬编码的默认值（Email Updates 和 New Templates 开启，其余关闭）。

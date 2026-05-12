### 描述

登录和注册页面上的 Google 和 Facebook 社交登录按钮点击后没有任何反应。

### 复现步骤

1. 打开登录页面（/login/）或注册页面（/signup/）
2. 在 "or continue with" 分隔线下方找到 Google 和 Facebook 按钮
3. 点击 Google 按钮
4. 点击 Facebook 按钮

### 期望行为

点击社交登录按钮后，应该触发对应平台的 OAuth 认证流程，或者至少显示一个提示说明该功能的状态。

### 实际行为

点击 Google 或 Facebook 按钮后完全没有任何反应，既没有跳转也没有提示信息。

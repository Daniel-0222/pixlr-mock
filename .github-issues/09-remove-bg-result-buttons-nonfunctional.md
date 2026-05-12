### 描述

在 Remove Background 工具中完成背景移除后，结果页面的 "Download PNG" 和 "Edit in Pixlr" 按钮点击后均无反应。

### 复现步骤

1. 打开 Remove Background 页面（/remove-background/）
2. 点击上传区域或拖入一张图片
3. 等待处理动画完成，显示结果对比页面
4. 点击 "Download PNG" 按钮
5. 点击 "Edit in Pixlr" 按钮

### 期望行为

- "Download PNG" 应该将去除背景后的图片以 PNG 格式下载到本地
- "Edit in Pixlr" 应该跳转到编辑器并加载处理后的图片

### 实际行为

两个按钮点击后均没有任何反应，不会触发下载也不会跳转到编辑器。

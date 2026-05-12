### 描述

AI 图片生成器生成图片后，每张图片下方的 "Edit in Pixlr" 按钮点击后没有任何反应，不会将图片传送到编辑器中。

### 复现步骤

1. 打开 AI 图片生成器页面（/ai-image-generator/）
2. 输入提示词并点击 "Generate Images" 生成图片
3. 点击任意一张生成图片下方的 "Edit in Pixlr" 按钮

### 期望行为

点击后应该跳转到 Pixlr X 或 Pixlr E 编辑器，并自动加载该 AI 生成的图片到画布上进行编辑。

### 实际行为

点击 "Edit in Pixlr" 按钮后没有任何反应，不会跳转到编辑器。

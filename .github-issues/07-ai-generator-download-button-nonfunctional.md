### 描述

AI 图片生成器生成图片后，每张图片下方的 "Download" 按钮点击后不会下载任何文件。

### 复现步骤

1. 打开 AI 图片生成器页面（/ai-image-generator/）
2. 在文本框中输入任意提示词（如 "a sunset over mountains"）
3. 点击 "Generate Images" 按钮等待生成完成
4. 在生成的图片结果区域，点击任意一张图片下方的 "Download" 按钮

### 期望行为

点击 Download 按钮后，应该将该 AI 生成的图片下载到本地。

### 实际行为

点击 Download 按钮后没有任何反应，不会触发文件下载。

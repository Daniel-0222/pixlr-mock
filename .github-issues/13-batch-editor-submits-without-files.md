### 描述

批量编辑器在没有上传任何文件的情况下点击 "Process Images" 按钮仍然会提交表单，并显示 "0 images processed" 的成功结果。

### 复现步骤

1. 打开批量编辑器页面（/batch-editor/）
2. 不上传任何图片
3. 直接点击底部的 "Process Images" 按钮

### 期望行为

如果没有选择任何图片，点击 "Process Images" 时应该提示用户需要先上传图片，不应该提交空的请求。

### 实际行为

表单直接提交并显示 "Processing Complete - 0 images processed with resize action" 的成功消息，好像处理成功了一样，但实际上没有任何图片被处理。

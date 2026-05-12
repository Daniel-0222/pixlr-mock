### 描述

页脚中的多个导航链接（Tutorials、Blog、Support、About、Careers、Press、Privacy Policy、Terms of Service）均为死链接，点击后不会跳转到任何页面。

### 复现步骤

1. 打开任意页面（如首页 /）
2. 滚动到页面底部的 Footer 区域
3. 在 "Resources" 栏目中依次点击 "Tutorials"、"Blog"、"Support"
4. 在 "Company" 栏目中依次点击 "About"、"Careers"、"Press"、"Privacy Policy"、"Terms of Service"

### 期望行为

每个链接应该跳转到对应的内容页面，显示相关的信息。

### 实际行为

所有这些链接均指向 "#"，点击后页面只是滚动到顶部，不会导航到任何实际内容页面。

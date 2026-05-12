### 描述

在 Pixlr X 和 Pixlr E 编辑器页面中，编辑器自身的菜单栏（File、Edit、Image、Filter、View）被网站主导航栏遮挡，几乎完全不可见且无法点击。

### 复现步骤

1. 登录后打开 Pixlr X 编辑器（/editor/x/）或 Pixlr E 编辑器（/editor/e/）
2. 观察页面顶部区域
3. 尝试点击 File、Edit、Image 等菜单项

### 期望行为

编辑器页面应该隐藏网站主导航栏，只显示编辑器自己的菜单栏（包含 File、Edit、Image、Filter、View 等菜单），以及 Save、Export、Undo、Redo 等按钮。在原始 pixlr.com 中，打开编辑器后网站导航栏会消失，取而代之的是编辑器专用的界面。

### 实际行为

网站主导航栏（Pixlr logo、Tools、Templates、Pricing、Dashboard、用户头像）始终固定在页面顶部，遮挡了编辑器菜单栏。编辑器的 File/Edit/Image/Filter/View 菜单被压缩在一个极窄的区域中，几乎看不到也无法操作。Save 和 Export 按钮也被遮挡。

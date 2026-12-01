# 圣诞树 · 手势与回忆

[打开圣诞树](https://mashouer.github.io/christmas-tree-v17.6/)

基于 [xiazhitian233/christmas-tree-v17.6](https://github.com/xiazhitian233/christmas-tree-v17.6) 的交互圣诞树，保留原版照片与音乐。

## 手机使用

- 用手机系统浏览器打开在线地址。iPhone 可使用 Safari，安卓可使用 Chrome。
- 点击「启用手势」并允许摄像头权限，默认使用前置镜头。
- 张手散开、握拳聚合、捏合抓取照片；绿色骨架线表示已经检测到手。
- 底部按钮可直接操作；点击「设置」修改祝福、上传照片与音乐。
- 手机布局支持竖屏、横屏与安全区域，默认减少粒子数量。

## 电脑使用

电脑打开同一地址，保留侧栏设置。空格聚合、Z 散开、X 抓取照片。

图片与音乐内嵌于 HTML；Three.js、MediaPipe 库与模型需要联网加载。摄像头需要 HTTPS 或 localhost 及浏览器授权。

## 验证范围

已检查 JavaScript 语法、手势逻辑和摄像头释放，并在 Chromium 的手机触屏模拟中验证 320×568、390×844、844×390 的布局与按钮，检查 1440×900 桌面布局。尚未在实体手机上实测摄像头。

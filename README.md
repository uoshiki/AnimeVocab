# AnimeVocab
AnimeVocab - 二次元日语背词工具 ✨

动手vibe了这个背词网页欸 ☆*: .｡. o(≧▽≦)o .｡.:*☆☆*: .｡. o(≧▽≦)o .｡.:*☆☆*: .｡. o(≧▽≦)o .｡.:*☆

左边记单词，右边看动漫，希望能让背词的过程变得稍微有趣一点～ 

(๑•̀ㅂ•́)و✧ 目前已经实现的功能：
- 超可爱的霓虹暗色系 UI，单卡片翻页。
- ←/→ 丝滑切词，空格键听发音。
- 原生 TTS 语音：标准语速（0.9x）和慢速（0.7x）。
- 本地缓存：用 localStorage 记住单词和进度。
- 内置翻译引擎：接入了 MyMemory API，自动查找中文释义。

(´；ω；`) 但是，遇到了一些需要帮忙的小问题：
1. 跨域问题（CORS）：目前必须通过本地 Python 服务器（server.py）启动才能稳定请求 API。如果直接双击打开 HTML，会被浏览器无情拦截。
2. Nadeshiko API 的 501 惨案：右侧想播放动漫片段，但接口一直报 501 错误或者无限加载。我怀疑是 POST 请求的姿势不对，或者这个接口已经废弃了……
3. MyMemory 对一些生僻词的支持不太好，如果你有更好用的免费词典 API，欢迎推荐～

🚀 启动你的背词结界：
1. 把仓库克隆到本地。
2. 确认电脑里装了 Python 3。
3. 在项目文件夹打开终端，输入：python server.py
4. 浏览器输入网址：http://localhost:8000/index.html 
5. 找一个 Nadeshiko API Key，填进 index.html 的 const NADESHIKO_API_KEY = ''; 里面就可以啦。

🛠️ 技术栈：
- 前端：纯原生 HTML + CSS + 原生 JavaScript（没有花里胡哨的框架，超轻量）。
- 后端：Python 自带的 http.server 和 socketserver（专门用来解开跨域封印）。

🤝 欢迎 Pull Request！
如果你修好了 Nadeshiko 的接口，或者优化了查词逻辑，请务必提交 PR (●'◡'●)！万分感谢！ (人 •͈ᴗ•͈)

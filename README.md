# Modern Control Theory Q&A

一份按前置依赖重新编排的现代控制理论中文题库。理论主线来自本地课程课件，工程与面试题型参考公开面经和权威数值计算文档。

## 阅读方式

优先打开 GitHub Pages 首页，从“前置知识”开始，按阶段进入完整问答。阶段页会直接按顺序展开题目，不需要来回跳转专题卷。

- 70 道精选问答
- 8 条顺序学习路径
- 7 个专题卷
- 移动端搜索、折叠与掌握进度
- 课件页码、面经和工程来源标签

## 本地构建

```powershell
powershell -ExecutionPolicy Bypass -File tools/build_site.ps1
```

生成内容位于 `docs/`，GitHub Pages 通过 Actions 自动部署。

## 内容边界

本仓库不包含课程 PDF 或全文转录。`notes/course_extraction_report.md` 仅保存关键词页码映射，便于核查与后续维护。

## License

本站原创整理内容与代码采用 MIT License。外部资料仍归各自权利人所有。

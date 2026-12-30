人工智能基础问答系统
====================

一、功能
  用户在图形界面中输入人工智能基础问题，系统通过关键词匹配从知识库中查找答案。
  支持多次提问，输入“退出”结束程序。

二、文件说明
  main.py             读取知识库、提取关键词、关键词分类、问题匹配
  gui.py              tkinter 图形界面（程序入口）
  knowledge_base.csv  知识库（字段：问题、答案、分类）
  requirements.txt    依赖库
  README.txt          说明文档

三、运行环境
  macOS
  Python 3.14.11
  jieba（tkinter 和 csv 随 Python 提供）

四、安装与运行
  1. 安装依赖：python3 -m pip install -r requirements.txt
  2. 启动系统：python3 gui.py
  以上命令需在项目文件夹中执行。

五、匹配原理
  1. 用 jieba 对问题分词，去掉停用词和标点，得到关键词集合。
  2. 按关键词建立索引（关键词 -> 问题），筛选出候选问题。
  3. 在候选问题中选择与用户关键词交集最多的问题，返回其答案。
  4. 若没有候选问题，提示未找到相关答案。

六、使用示例
  什么是过拟合
  机器学习和深度学习的区别
  什么是监督学习

七、局限
  仅按关键词字面匹配，不能识别同义词和不同的表达方式。

八、项目地址
  github.com/rongzhang-vivant/ai-question-systemß

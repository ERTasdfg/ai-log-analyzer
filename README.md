\# AI API日志分析器



这是一个使用Python开发的AI接口日志分析工具，可以读取CSV日志、统计请求情况，并将结果保存为JSON报告。



\## 功能



\- 读取CSV格式的API日志

\- 检测重复请求和无效请求

\- 统计成功率和模型调用次数

\- 统计慢请求和最大延迟请求

\- 支持自定义慢请求阈值

\- 支持命令行参数

\- 支持JSON报告输出

\- 包含pytest自动化测试



\## 项目结构



```text

ai-log-analyzer/

├── data/

│   └── sample\_logs.csv

├── src/

│   ├── \_\_init\_\_.py

│   └── analyzer.py

├── tests/

│   ├── test\_analyzer.py

│   └── test\_cli.py

├── main.py

├── README.md

└── .gitignore


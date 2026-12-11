# AI API日志分析器

这是一个使用Python开发的AI接口日志分析工具，可以读取CSV日志、统计请求情况，并将分析结果保存为JSON报告。

## 功能

- 读取CSV格式的API日志
- 检测重复请求和无效请求
- 统计成功率和模型调用次数
- 统计慢请求和最大延迟请求
- 支持自定义慢请求阈值
- 支持命令行参数
- 支持JSON报告输出
- 包含pytest自动化测试

## 项目结构

```text
ai-log-analyzer/
├── data/
│   └── sample_logs.csv
├── src/
│   ├── __init__.py
│   └── analyzer.py
├── tests/
│   ├── test_analyzer.py
│   └── test_cli.py
├── main.py
├── README.md
└── .gitignore
├── requirements.txt
```

## 安装依赖

激活虚拟环境后安装项目依赖：

```cmd
python -m pip install -r requirements.txt
```

## 运行项目

激活虚拟环境：

```cmd
.venv\Scripts\activate
```

使用默认参数运行：

```cmd
python main.py
```

自定义输入、输出和慢请求阈值：

```cmd
python main.py --input data/sample_logs.csv --output output/report.json --slow-threshold 1000
```

查看命令行帮助：

```cmd
python main.py --help
```

## 运行测试

```cmd
python -m pytest -v
```

## 输出内容

生成的JSON报告包含：

- 有效请求数量
- 重复和无效请求ID
- 成功及失败请求数量
- 请求成功率
- 成功请求Token总量
- 平均请求延迟
- 不同模型的请求数量
- 慢请求及最大延迟请求
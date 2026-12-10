from pprint import pprint

from src.analyzer import analyze_logs, load_logs, save_report


def main():
    input_path = "data/sample_logs.csv"
    output_path = "output/report.json"

    logs = load_logs(input_path)
    report = analyze_logs(logs)
    save_report(report, output_path)

    print(f"读取成功，共读取 {len(logs)} 条原始日志")
    print("分析结果：")
    pprint(report, sort_dicts=False)
    print(f"报告已保存：{output_path}")


if __name__ == "__main__":
    main()
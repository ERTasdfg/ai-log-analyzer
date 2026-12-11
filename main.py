import sys
import argparse
from pprint import pprint

from src.analyzer import analyze_logs, load_logs, save_report


def parse_args():
    parser = argparse.ArgumentParser(
        description="AI API日志分析器"
    )

    parser.add_argument(
        "--input",
        default="data/sample_logs.csv",
        help="输入CSV文件路径"
    )

    parser.add_argument(
        "--output",
        default="output/report.json",
        help="输出JSON文件路径"
    )

    parser.add_argument(
        "--slow-threshold",
        type=int,
        default=800,
        help="慢请求延迟阈值，单位为毫秒"
    )

    return parser.parse_args()


def main():
    try:
        args = parse_args()

        if args.slow_threshold < 0:
            raise ValueError("慢请求阈值不能小于0")

        logs = load_logs(args.input)

        report = analyze_logs(
            logs,
            slow_threshold=args.slow_threshold
        )

        save_report(report, args.output)

        print(f"读取成功，共读取 {len(logs)} 条原始日志")
        print("分析结果：")
        pprint(report, sort_dicts=False)
        print(f"报告已保存：{args.output}")

        return 0

    except (FileNotFoundError, ValueError) as error:
        print(f"错误：{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

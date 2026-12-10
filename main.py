from pprint import pprint

from src.analyzer import load_logs


def main():
    logs = load_logs("data/sample_logs.csv")

    print(f"读取成功，共读取 {len(logs)} 条日志")
    print("第一条日志：")
    pprint(logs[0])


if __name__ == "__main__":
    main()
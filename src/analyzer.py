import csv
from pathlib import Path


REQUIRED_COLUMNS = {
    "request_id",
    "user",
    "model",
    "status",
    "tokens",
    "latency_ms"
}


def load_logs(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"找不到输入文件：{path}"
        )

    logs = []

    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)

        actual_columns = set(reader.fieldnames or [])
        missing_columns = REQUIRED_COLUMNS - actual_columns

        if missing_columns:
            missing_text = ", ".join(sorted(missing_columns))
            raise ValueError(
                f"CSV缺少必需字段：{missing_text}"
            )

        for line_number, row in enumerate(reader, start=2):
            row["request_id"] = row["request_id"].strip()
            row["user"] = row["user"].strip()
            row["model"] = row["model"].strip()

            try:
                row["status"] = int(row["status"])
                row["tokens"] = int(row["tokens"])
                row["latency_ms"] = int(row["latency_ms"])

            except ValueError as error:
                raise ValueError(
                    f"CSV第{line_number}行包含无效数字"
                ) from error

            logs.append(row)

    return logs
def analyze_logs(logs):
    seen_request_ids = set()
    duplicate_request_ids = set()
    invalid_request_ids = set()

    valid_request_count = 0
    success_count = 0
    total_success_tokens = 0
    total_latency_ms = 0

    model_count = {}
    failed_request_ids = []

    for log in logs:
        request_id = log["request_id"]
        user = log["user"]
        model = log["model"]
        status = log["status"]
        tokens = log["tokens"]
        latency_ms = log["latency_ms"]
        if request_id in seen_request:
          

        # 第二步：记录第一次出现的request_id

        # 第三步：检查记录是否合法

        # 第四步：统计有效请求数量和延迟

        # 第五步：统计模型数量

        # 第六步：分别处理成功和失败请求

    # 第七步：安全计算成功率

    # 第八步：安全计算平均延迟

    report = {
        "valid_request_count": valid_request_count,
        "duplicate_request_ids": sorted(duplicate_request_ids),
        "invalid_request_ids": sorted(invalid_request_ids),
        "success_count": success_count,
        "failure_count": valid_request_count - success_count,
        "success_rate": success_rate,
        "total_success_tokens": total_success_tokens,
        "average_latency_ms": average_latency_ms,
        "model_count": model_count,
        "failed_request_ids": failed_request_ids
    }

    return report
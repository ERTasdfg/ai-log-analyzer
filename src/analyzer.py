import csv
import json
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


def analyze_logs(logs, slow_threshold=800):
    seen_request_ids = set()
    duplicate_request_ids = set()
    invalid_request_ids = set()
    valid_request_count = 0
    success_count = 0
    total_success_tokens = 0
    total_latency_ms = 0
    model_count = {}
    failed_request_ids = []
    slow_request_ids = []
    max_latency_request = None
    for log in logs:
        request_id = log["request_id"]
        user = log["user"]
        model = log["model"]
        status = log["status"]
        tokens = log["tokens"]
        latency_ms = log["latency_ms"]
        if request_id in seen_request_ids:
            duplicate_request_ids.add(request_id)
            continue
        seen_request_ids.add(request_id)
        if not request_id or not user or not model or tokens < 0 or latency_ms < 0:
            invalid_request_ids.add(request_id)
            continue
        if (
                max_latency_request is None
                or latency_ms > max_latency_request["latency_ms"]
        ):
            max_latency_request = {
                "request_id": request_id,
                "latency_ms": latency_ms
            }
        valid_request_count += 1
        total_latency_ms += latency_ms
        model_count[model] = model_count.get(model, 0) + 1
        if latency_ms >= slow_threshold:
            slow_request_ids.append(request_id)
        if status == 200:
            success_count += 1
            total_success_tokens += tokens
        else:
            failed_request_ids.append(request_id)
    if valid_request_count > 0:
        success_rate = round((success_count * 100) / valid_request_count, 2)
        average_latency_ms = round(total_latency_ms / valid_request_count, 2)
    else:
        success_rate = 0.0
        average_latency_ms = 0.0
    slow_request_count = len(slow_request_ids)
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
        "failed_request_ids": failed_request_ids,
        "slow_request_ids": slow_request_ids,
        "slow_request_count": slow_request_count,
        "max_latency_request": max_latency_request
    }

    return report


def save_report(report, output_path):
    path = Path(output_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with path.open(
            "w",
            encoding="utf-8"
    ) as file:
        json.dump(
            report,
            file,
            ensure_ascii=False,
            indent=2
        )

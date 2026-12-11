import sys

from main import main


def test_main_returns_error_for_missing_file(monkeypatch, capsys):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "--input",
            "data/not_exist.csv"
        ]
    )

    exit_code = main()
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "找不到输入文件" in captured.err


def test_main_returns_error_for_negative_threshold(monkeypatch, capsys):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            "--slow-threshold",
            "-10"
        ]
    )

    exit_code = main()
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "慢请求阈值不能小于0" in captured.err

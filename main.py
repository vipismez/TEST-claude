"""TEST-claude 项目入口：显示系统详细信息的演示小程序。

仅使用 Python 标准库，无第三方依赖。
"""

from __future__ import annotations

import datetime
import os
import platform
import shutil
import sys


def _human_readable(num: float) -> str:
    """把字节数转换为易读的字符串，例如 "3.8GiB"。"""
    units = ("B", "KiB", "MiB", "GiB", "TiB")
    for unit in units:
        if num < 1024 or unit == units[-1]:
            return f"{num:.1f} {unit}"
        num /= 1024
    return f"{num:.1f} {units[-1]}"


def _current_user() -> str:
    """返回当前登录用户名；失败时回退到环境变量 USER。"""
    try:
        return os.getlogin()
    except OSError:
        return os.environ.get("USER", "未知")


def _memory_info() -> tuple[float | None, float | None]:
    """读取 /proc/meminfo 获取物理内存总量与可用量（字节）。

    仅 Linux 下可用；读取失败时返回 (None, None)，由调用方兜底。
    """
    try:
        with open("/proc/meminfo", encoding="utf-8") as f:
            fields = {}
            for line in f:
                key, rest = line.split(":", 1)
                fields[key] = int(rest.split()[0]) * 1024  # kB -> B
        return float(fields["MemTotal"]), float(fields["MemAvailable"])
    except (OSError, KeyError, ValueError):
        return None, None


def _load_average() -> str:
    """返回 1/5/15 分钟平均负载；非 Unix 平台显示"不支持"。"""
    try:
        load = os.getloadavg()
    except (OSError, AttributeError):
        return "不支持"
    return "、".join(f"{v:.2f}" for v in load) + "（1/5/15 分钟）"


def _memory_line() -> str:
    """返回"总内存 / 可用内存"的单行描述。"""
    total, available = _memory_info()
    if total is None or available is None:
        return "未知（仅 Linux 支持）"
    return f"总量 {_human_readable(total)}，可用 {_human_readable(available)}"


def _disk_line() -> str:
    """返回根分区"总量 / 已用 / 可用"的单行描述。"""
    try:
        usage = shutil.disk_usage("/")
    except OSError:
        return "未知"
    return (
        f"总量 {_human_readable(usage.total)}，"
        f"已用 {_human_readable(usage.used)}，"
        f"可用 {_human_readable(usage.free)}"
    )


def main() -> None:
    """打印当前系统的各项详细信息。"""
    entries = [
        ("主机名", platform.node()),
        ("操作系统", f"{platform.system()} {platform.release()}"),
        ("系统版本", platform.version()),
        ("平台架构", platform.machine()),
        ("处理器", platform.processor() or "未知（平台未上报）"),
        ("Python 版本", platform.python_version()),
        ("解释器路径", sys.executable),
        ("当前用户", _current_user()),
        ("工作目录", os.getcwd()),
        ("当前时间", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        ("CPU 核心数", str(os.cpu_count() or "未知")),
        ("CPU 负载", _load_average()),
        ("物理内存", _memory_line()),
        ("磁盘 /", _disk_line()),
    ]

    print("=" * 44)
    print("系统详细信息")
    print("=" * 44)
    for label, value in entries:
        print(f"{label:<10} : {value}")
    print("=" * 44)


if __name__ == "__main__":
    main()
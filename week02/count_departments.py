import json
import sys
from collections import Counter

def main():
    file_path = sys.argv[1] if len(sys.argv) > 1 else "contacts.json"

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            contacts = json.load(f)
    except FileNotFoundError:
        print(f"错误：找不到文件 {file_path}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"错误：{file_path} 不是有效的 JSON 文件")
        sys.exit(1)

    dept_counts = Counter(c.get("department", "未分配") for c in contacts)

    print("部门人数统计：")
    for dept, count in dept_counts.items():
        print(f"{dept}: {count} 人")

if __name__ == "__main__":
    main()

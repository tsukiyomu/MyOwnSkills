"""Render one research history to a portable HTML roadmap and optional companion notes."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "roadmap.html"
STATES = {
    "baseline": "基线",
    "planned": "待检查",
    "review": "已复核",
    "empty": "无新增",
    "missed": "漏检",
    "final": "已汇总",
}
FIELDS = {
    "plan": "要核对的问题",
    "before": "校准前",
    "change": "校准带来的变化",
    "evidence": "核对结果",
    "decision": "本次判断",
    "next": "下次复查",
}


def require_text(item, *keys):
    for key in keys:
        if not isinstance(item.get(key), str) or not item[key].strip():
            raise ValueError(f"缺少非空文本 {key}，请检查 {item.get('id', '当前条目')}")


def validate(data):
    require_text(data, "title", "goal", "summary")
    if not isinstance(data.get("steps"), list) or not data["steps"]:
        raise ValueError("steps 至少需要一条记录")
    ids = set()
    for step in data["steps"]:
        require_text(step, "id", "label", "topic", "kind", "question")
        key = step["id"]
        if key in ids or not re.fullmatch(r"[\w-]+", key):
            raise ValueError(f"重复或无效的轮次标识 {key}")
        ids.add(key)
        kind = step["kind"]
        if kind not in STATES:
            raise ValueError(f"{key} 缺少有效状态")
        if kind == "planned":
            require_text(step, "plan")
            if any(step.get(k) for k in ("observed", "evidence", "decision", "branches", "rates", "change", "next")):
                raise ValueError(f"{key} 尚未执行，不能填写结果")
        elif kind == "missed":
            require_text(step, "evidence")
        else:
            require_text(step, "observed", "evidence", "decision")
        for branch in step.get("branches", []):
            require_text(branch, "name", "why", "when")
        for title, url in step.get("sources", []):
            if not title or not url or urlsplit(url).scheme not in ("", "https", "http"):
                raise ValueError(f"{key} 请用相对路径或网页链接")
        if step.get("rates"):
            require_text(step, "metric")
            for label, n, total in step["rates"]:
                if not label or not (isinstance(n, int) and isinstance(total, int)
                                     and total > 0 and 0 <= n <= total):
                    raise ValueError(f"{key} 比例需要有效的计数和正分母")


def markdown(data, html_name):
    lines = [f"# {data['title']}", f"[打开交互路线图]({html_name})　{data.get('period', '')}",
             data["goal"], f"**当前判断**　{data['summary']}"]
    for note in data.get("notes", []):
        lines.append(note)
    for step in data["steps"]:
        state = STATES[step["kind"]]
        suffix = "" if step["label"] == state else f" · {state}"
        lines.append(f"## {step['label']} · {step['topic']}{suffix}")
        lines.append(f"[{step['question']}]({html_name}#{step['id']})　{step.get('observed', '')}".rstrip())
        for field, name in FIELDS.items():
            if step.get(field):
                lines.append(f"**{name}**　{step[field]}")
        if step.get("rates"):
            lines.append(f"**{step['metric']}**　" + "　·　".join(
                f"{label} {n}/{total}（{n/total:.2%}）" for label, n, total in step["rates"]))
        for i, branch in enumerate(step.get("branches", [])):
            tag = branch.get("tag") or ("首选" if i == 0 else "备选")
            lines.append(f"- **{tag} · {branch['name']}**　{branch['why']}　{branch['when']}")
        if step.get("sources"):
            lines.append(" · ".join(f"[{title}](<{url}>)" for title, url in step["sources"]))
    return "\n\n".join(lines) + "\n"


def render(path, with_markdown):
    if path.suffix.lower() != ".json":
        raise ValueError("输入应为 .json 文件")
    data = json.loads(path.read_text(encoding="utf-8"))
    validate(data)
    view = path.with_suffix(".html")
    notes = path.with_suffix(".md")
    payload = dict(data, states=STATES, notesFile=notes.name if with_markdown else "")
    encoded = json.dumps(payload, ensure_ascii=False).replace("<", r"\u003c")
    page = TEMPLATE.read_text(encoding="utf-8").replace("__ROADMAP_JSON__", encoded)
    outputs = {view: page}
    if with_markdown:
        outputs[notes] = markdown(data, view.name)
    for dest, content in outputs.items():
        tmp = dest.with_suffix(dest.suffix + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(dest)
        print(dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("--markdown", action="store_true", help="同时生成同名 Markdown 记录")
    args = parser.parse_args()
    try:
        render(args.data, args.markdown)
    except (OSError, KeyError, ValueError, TypeError, AttributeError) as error:
        parser.error(str(error))

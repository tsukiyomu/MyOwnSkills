# 交互式研究路线图

在项目现有的研究记录旁保存一份 `roadmap.json`。优先沿用已有可交互路线图及其数据源。有其他日志时只摘影响决策的事实并链接原文。若只有静态计划，保留它，在相邻目录增加交互图入口。跨仓库按项目约定链接。

以下是假设示例。轮次、分支和结论按实际情况替换。

```json
{
  "title": "检索质量研究路线图",
  "period": "第 1 至 5 轮",
  "goal": "在相同响应时间内，让更多问题得到有出处的正确回答。",
  "summary": "抽查中主要缺口发生在检索阶段。先复核漏召回。",
  "steps": [
    {
      "id": "r5",
      "label": "第 5 轮",
      "topic": "覆盖范围",
      "kind": "review",
      "observed": "第 5 轮结束",
      "question": "继续优化排序能覆盖多少错误？",
      "before": "计划继续调整排序权重。",
      "change": "抽查时把没有召回正确文档的问题也算进来。",
      "evidence": "20 个错误里有 14 个未召回正确文档。抽查范围只有一个主题。",
      "decision": "先检查漏召回，保留原排序作对照。",
      "branches": [
        {"name": "检查漏召回", "why": "排序只能影响已召回的文档。", "when": "另一个主题也以漏召回为主时，优先优化检索。"},
        {"name": "调整排序", "tag": "暂缓", "why": "本次最多影响其余 6 个错误。", "when": "若新主题的问题主要出在文档排序，就改做排序对照。"}
      ],
      "next": "下一轮先用另一主题检验这个判断。"
    }
  ]
}
```

在数据文件所在目录运行以下命令。其他安装位置可将脚本路径改成当前技能目录下的 `scripts/render.py`。

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/research-direction-review/scripts/render.py" roadmap.json
```

生成同名 HTML，可直接离线打开。需要同步生成 Markdown 时加 `--markdown`，该选项会覆盖同名 .md，仅在专用输出位置使用。更新 JSON 后重新生成，保留原有步骤和标识。打开页面检查轮次切换、分支理由与证据链接。可用 `roadmap.html#r5` 指向一轮。

## 记录规则

- `title`、`goal`、`summary` 和非空 `steps` 必填。`period` 与 `notes`（一组简短说明）可省。按时间排列，`id` 唯一，只用文字、数字、下划线和连字符。各步保留 `label`、`topic`、`question`、`kind`。
- 已有记录用 `review`，起始对照用 `baseline`，已查但没有新增材料用 `empty`，终评用 `final`。都需要 `observed`、`evidence` 和 `decision`。按实际补充 `before`、`change`、`next`。无新增时写清证据边界。检查次数不含起始对照和漏检。
- 在 `before` 留下原计划及已有人工意见，`change` 只写新增判断，`evidence` 与 `decision` 说明哪些已落实、适用边界和证据局限，`next` 写能改变决定的下一项验证。后续复查引用原步骤，避免重复计功。已复盘但未改变判断仍用 `review`。评估技能本身时参见[校准效果与专用化判断](effectiveness.md)。
- 待核对用 `planned`，只填问题和 `plan`，实际复核后更新同一项并保留原计划。漏检用 `missed`，在 `evidence` 写明缺口。
- 有分岔时把当时的首选放在 `branches` 第一项。每项填写名称 `name`、依据 `why` 和维持或换路条件 `when`，可用 `tag` 标注“建议”“暂缓”等。没有分岔就省略。
- 证据用 `"sources": [["原始报告", "report.md#case"]]`，支持相对路径和 HTTP(S) 链接。需要比较比例时可附 `"metric": "漏召回占比", "rates": [["主题 A", 14, 20]]`。各行依次是名称、分子、正分母。不同口径的数据分开说明。

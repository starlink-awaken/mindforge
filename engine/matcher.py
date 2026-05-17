"""
MindForge 智能匹配引擎 — 根据需求匹配思维工具
==============================================
输入: 目标描述 + 上下文关键词
输出: 匹配的方法论/策略/模式/原则/理论/技能 + 使用建议

用法:
    python3 engine/matcher.py "分析新能源汽车市场"
    python3 engine/matcher.py --goal "设计数字化平台" --context "政府,教育,科技"
"""
import json, re
from pathlib import Path

CATALOG_PATH = Path(__file__).parent.parent / "catalog" / "catalog.json"

class MindForge:
    def __init__(self):
        self.catalog = json.loads(CATALOG_PATH.read_text()) if CATALOG_PATH.exists() else {"tools": []}

    def match(self, goal, context=""):
        """根据目标+上下文匹配工具"""
        search_text = f"{goal} {context}".lower()
        results = {"methodologies": [], "strategies": [], "patterns": [],
                    "principles": [], "theories": [], "skills": []}

        for tool in self.catalog.get("tools", []):
            score = 0
            matched_keywords = []
            for kw in tool.get("keywords", []):
                if kw.lower() in search_text:
                    score += 1
                    matched_keywords.append(kw)

            if score > 0:
                category = tool["category"]
                if category in results:
                    results[category].append({
                        "id": tool["id"],
                        "name": tool["name"],
                        "score": score,
                        "matched": matched_keywords,
                        "description": tool.get("description", ""),
                        "applies_to": tool.get("applies_to", ""),
                    })

        # 排序
        for cat in results:
            results[cat].sort(key=lambda t: t["score"], reverse=True)
            results[cat] = results[cat][:3]  # 每类最多3个

        return results

    def to_ontoderive(self, goal, context=""):
        """输出为OntoDerive可用的inferences格式"""
        matched = self.match(goal, context)
        lines = [f"# MindForge 思维工具匹配 — {goal}", ""]

        for category, tools in matched.items():
            if not tools: continue
            cat_name = self.catalog["categories"].get(category, category)
            lines.append(f"## {category} — {cat_name}")
            for t in tools:
                lines.append(f"\n### {t['id']}: {t['name']} (匹配度: {t['score']})")
                lines.append(f"- 描述: {t['description']}")
                lines.append(f"- 适用: {t['applies_to']}")
                lines.append(f"- 匹配关键词: {', '.join(t['matched'])}")
            lines.append("")

        return "\n".join(lines)

    def report(self, goal, context=""):
        """终端输出匹配报告"""
        matched = self.match(goal, context)
        print(f"\n{'═'*50}")
        print(f"  MindForge 思维工具匹配")
        print(f"  目标: {goal}")
        if context: print(f"  上下文: {context}")
        print(f"{'═'*50}\n")

        total = 0
        for category, tools in matched.items():
            if not tools: continue
            cat_name = self.catalog["categories"].get(category, category)
            print(f"  📂 {category} — {cat_name}")
            for t in tools:
                print(f"    {t['id']} {t['name']} (匹配度:{t['score']}) — {t['description'][:40]}")
                total += 1

        print(f"\n  共匹配 {total} 个工具")
        return matched


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="MindForge 思维工具匹配引擎")
    parser.add_argument("goal", nargs="?", default="", help="目标描述")
    parser.add_argument("--goal", dest="goal2", help="目标描述")
    parser.add_argument("--context", help="上下文/领域描述")
    parser.add_argument("--ontoderive", action="store_true", help="输出OntoDerive格式")
    args = parser.parse_args()

    mf = MindForge()
    goal = args.goal or args.goal2 or "分析"
    context = args.context or ""

    if args.ontoderive:
        print(mf.to_ontoderive(goal, context))
    else:
        matched = mf.report(goal, context)
        if matched:
            print("\n💡 使用建议: 将以上工具作为分析框架, 在 OntoDerive 的 inferences/ 中建立对应的推导结构")

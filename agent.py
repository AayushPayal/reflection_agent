import json
import os
import sys
import time
from pathlib import Path

class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    CYAN    = "\033[96m"
    YELLOW  = "\033[93m"
    GREEN   = "\033[92m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    RED     = "\033[91m"
    WHITE   = "\033[97m"

def load_tree(path: str) -> dict:
    with open(path, "r") as f:
        data = json.load(f)
    return {node["id"]: node for node in data["nodes"]}, data.get("nodes", [])

class State:
    def __init__(self):
        self.answers = {}
        self.signals = {
            "axis1": {"internal": 0, "external": 0, "mixed": 0},
            "axis2": {"contribution": 0, "entitlement": 0, "mixed": 0},
            "axis3": {"altro": 0, "self": 0, "mixed": 0},
        }

    def record_signal(self, signal: str):
        if not signal:
            return
        parts = signal.split(":")
        if len(parts) == 2:
            axis, pole = parts
            if axis in self.signals and pole in self.signals[axis]:
                self.signals[axis][pole] += 1

    def dominant(self, axis: str) -> str:
        counts = self.signals[axis]
        best = max(counts, key=lambda k: counts[k])
        vals = list(counts.values())
        if vals.count(vals[0]) == len(vals):
            return "mixed"
        return best

    def store_answer(self, node_id: str, label: str):
        self.answers[node_id] = label

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def slow_print(text: str, color: str = C.WHITE, delay: float = 0.018):
    for ch in text:
        sys.stdout.write(color + ch + C.RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def print_divider():
    print(f"\n{C.DIM}{'─' * 60}{C.RESET}\n")

def interpolate(text: str, state: State) -> str:
    for node_id, label in state.answers.items():
        text = text.replace("{" + node_id + ".answer}", label)
    for axis in ["axis1", "axis2", "axis3"]:
        text = text.replace("{" + axis + ".dominant}", state.dominant(axis))
    return text

def build_summary(node: dict, state: State) -> str:
    templates = node.get("summary_templates", {})
    a1 = state.dominant("axis1")
    a2 = state.dominant("axis2")
    a3 = state.dominant("axis3")

    axis1_sum = templates.get("axis1", {}).get(a1, a1)
    axis2_sum = templates.get("axis2", {}).get(a2, a2)
    axis3_sum = templates.get("axis3", {}).get(a3, a3)

    combo_key = f"{a1}+{a2}+{a3}"
    closing = templates.get("closing", {}).get(
        combo_key,
        "Every day is data. You showed up and reflected — that's already more than most."
    )

    text = node["text"]
    text = text.replace("{axis1.dominant}", a1)
    text = text.replace("{axis2.dominant}", a2)
    text = text.replace("{axis3.dominant}", a3)
    text = text.replace("{axis1.summary}", axis1_sum)
    text = text.replace("{axis2.summary}", axis2_sum)
    text = text.replace("{axis3.summary}", axis3_sum)
    text = text.replace("{closing_reflection}", closing)
    return text

def handle_start(node: dict, state: State) -> str:
    print_divider()
    slow_print("  " + node["text"], C.CYAN)
    print()
    input(f"  {C.DIM}Press Enter to begin...{C.RESET}")
    return node["target"]

def handle_question(node: dict, state: State) -> str:
    print_divider()
    text = interpolate(node["text"], state)
    slow_print("  " + text, C.YELLOW)
    print()

    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {C.BOLD}{C.BLUE}{i}.{C.RESET}  {opt['label']}")
    print()

    while True:
        try:
            raw = input(f"  {C.DIM}Your choice (1-{len(options)}): {C.RESET}").strip()
            choice = int(raw)
            if 1 <= choice <= len(options):
                selected = options[choice - 1]
                state.store_answer(node["id"], selected["label"])
                state.record_signal(selected.get("signal"))
                print(f"\n  {C.GREEN}✓ {selected['label']}{C.RESET}")
                time.sleep(0.8)
                return node["target"]
            else:
                print(f"  {C.RED}Please enter a number between 1 and {len(options)}.{C.RESET}")
        except (ValueError, KeyboardInterrupt):
            print(f"  {C.RED}Please enter a valid number.{C.RESET}")

def handle_decision(node: dict, state: State, nodes: dict) -> str:
    parent_id = node["parentId"]
    parent_answer_label = state.answers.get(parent_id, "")

    parent_node = nodes.get(parent_id, {})
    answer_value = None
    for opt in parent_node.get("options", []):
        if opt["label"] == parent_answer_label:
            answer_value = opt["value"]
            break

    for rule in node["options"]:
        condition = rule["condition"]

        if condition.startswith("answer="):
            allowed = condition.replace("answer=", "").split(",")
            if answer_value in allowed:
                return rule["target"]

        elif "axis" in condition and ".dominant=" in condition:
            parts = condition.split("=")
            axis_key = parts[0].strip()
            expected = parts[1].strip()
            axis = axis_key.split(".")[0]
            if state.dominant(axis) == expected:
                return rule["target"]

    return node["options"][0]["target"]

def handle_reflection(node: dict, state: State) -> str:
    print_divider()
    text = interpolate(node["text"], state)
    slow_print("  " + text, C.MAGENTA, delay=0.012)
    state.record_signal(node.get("signal"))
    print()
    input(f"  {C.DIM}Press Enter to continue...{C.RESET}")
    return node["target"]

def handle_bridge(node: dict, state: State) -> str:
    print_divider()
    slow_print("  ── " + node["text"], C.DIM, delay=0.01)
    time.sleep(1.2)
    return node["target"]

def handle_summary(node: dict, state: State) -> str:
    print_divider()
    print(f"  {C.BOLD}{C.CYAN}Today's Reflection{C.RESET}\n")
    summary_text = build_summary(node, state)
    for line in summary_text.strip().split("\n"):
        slow_print("  " + line, C.WHITE, delay=0.010)
        if line.strip():
            time.sleep(0.3)
    print()
    input(f"  {C.DIM}Press Enter to close...{C.RESET}")
    return node["target"]

def handle_end(node: dict, state: State) -> None:
    print_divider()
    slow_print("  " + node["text"], C.DIM)
    print()

def walk(tree_path: str):
    nodes, _ = load_tree(tree_path)
    state = State()

    clear()
    print(f"\n  {C.BOLD}{C.CYAN}Daily Reflection{C.RESET}")
    print(f"  {C.DIM}End-of-day · Three axes · ~5 minutes{C.RESET}\n")

    current_id = "START"

    while current_id:
        node = nodes.get(current_id)
        if not node:
            print(f"{C.RED}Error: node '{current_id}' not found.{C.RESET}")
            break

        ntype = node["type"]

        if ntype == "start":
            current_id = handle_start(node, state)
        elif ntype == "question":
            current_id = handle_question(node, state)
        elif ntype == "decision":
            current_id = handle_decision(node, state, nodes)
        elif ntype == "reflection":
            current_id = handle_reflection(node, state)
        elif ntype == "bridge":
            current_id = handle_bridge(node, state)
        elif ntype == "summary":
            current_id = handle_summary(node, state)
        elif ntype == "end":
            handle_end(node, state)
            break
        else:
            print(f"{C.RED}Unknown node type: {ntype}{C.RESET}")
            break

if __name__ == "__main__":
    tree_file = Path(__file__).parent / "tree" / "reflection-tree.json"

    if not tree_file.exists():
        print(f"Error: tree file not found at {tree_file}")
        sys.exit(1)

    try:
        walk(str(tree_file))
    except KeyboardInterrupt:
        print(f"\n\n  {C.DIM}Session ended early. See you tomorrow.{C.RESET}\n")
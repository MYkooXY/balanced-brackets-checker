import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENERS = set("([{")

def balanced(line):
    stack = []
    for ch in line:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack

def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()
    lines = text.splitlines()
    out = ["true" if balanced(line) else "false" for line in lines]
    if out:
        sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()

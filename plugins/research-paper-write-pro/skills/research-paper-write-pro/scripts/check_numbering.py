"""Check figure, table and reference numbering in a Markdown paper draft.

Usage: python check_numbering.py draft.md

Conventions checked:
  captions      **Figure N.** / **Table N.**
  citations     Fig. N, Figs. N, Figure N, Table N  (N may be followed by (a), (b) ...)
  references    [n], [n, m], [n-m] in the body; a numbered list under a "References" heading

For figures and tables the captions must run 1, 2, 3 ... and the first citations must appear
in the same order. For references the first citations must run 1, 2, 3 ... and match the list.
Also reports Korean particles that do not agree with the number before them (e.g. "Fig. 8와").
"""
import re
import sys


def first_seen(nums):
    out = []
    for n in nums:
        if n not in out:
            out.append(n)
    return out


def report(name, captions, cited):
    ok = True
    want = list(range(1, len(captions) + 1))
    if captions != want:
        ok = False
        print(f"[{name}] caption order is {captions}, expected {want}")
    order = first_seen(cited)
    if order != sorted(order):
        ok = False
        print(f"[{name}] first citations are out of order: {order}")
    for n in sorted(set(cited) - set(captions)):
        ok = False
        print(f"[{name}] {n} is cited but has no caption")
    for n in sorted(set(captions) - set(cited)):
        ok = False
        print(f"[{name}] {n} has a caption but is never cited")
    if ok:
        print(f"[{name}] OK: {len(captions)} captions, cited in order")
    return ok


def particles(body):
    """Korean particle after a figure/table number must agree with how the number is read."""
    final = {0: True, 1: True, 2: False, 3: True, 4: False, 5: False, 6: True, 7: True, 8: True, 9: False}  # 영 일 이 삼 사 오 육 칠 팔 구
    pairs = {"과": True, "와": False, "은": True, "는": False, "이": True, "가": False, "을": True, "를": False}
    bad = []
    for m in re.finditer(r"((?:Fig\.|Table)\s*(\d+)(?:\([a-z]\))?)(과|와|은|는|이|가|을|를)(?=[\s,.)])", body):
        n = int(m.group(2))
        has_final = final[n % 10] if n % 10 or n == 0 else True      # 10, 20 ... end in 십
        if m.group(1).endswith(")"):
            continue                                                  # (a), (b): read as a letter, skip
        if pairs[m.group(3)] != has_final:
            bad.append(m.group(0))
    return bad


def main(path):
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^#+\s*(References|참고문헌)\s*$", text, re.M)
    body, refs = (text[:m.start()], text[m.end():]) if m else (text, "")

    ok = True
    for name, cap, cite in (("Figure", r"\*\*Figure (\d+)\.\*\*", r"(?:Figs?\.|Figures?)\s*(\d+)"),
                            ("Table", r"\*\*Table (\d+)\.\*\*", r"Tables?\s*(\d+)")):
        captions = [int(n) for n in re.findall(cap, body)]
        nocap = re.sub(r"\*\*(?:Figure|Table) \d+\.\*\*", "", body)
        cited = [int(n) for n in re.findall(cite, nocap)]
        ok &= report(name, captions, cited)

    cited = []
    for grp in re.findall(r"\[(\d+(?:\s*[,\-–]\s*\d+)*)\]", body):
        for part in re.split(r"\s*,\s*", grp):
            ab = [int(x) for x in re.split(r"\s*[\-–]\s*", part)]
            cited += list(range(ab[0], ab[-1] + 1))
    listed = [int(n) for n in re.findall(r"^\s*\[?(\d+)[\].]\s", refs, re.M)]
    order = first_seen(cited)
    if listed or cited:
        ref_ok = True
        if order != list(range(1, len(order) + 1)):
            ref_ok = False
            print(f"[Reference] first citations are not 1, 2, 3 ...: {order}")
        if listed != list(range(1, len(listed) + 1)):
            ref_ok = False
            print(f"[Reference] list numbering is {listed}")
        for n in sorted(set(cited) - set(listed)):
            ref_ok = False
            print(f"[Reference] [{n}] is cited but not in the list")
        for n in sorted(set(listed) - set(cited)):
            ref_ok = False
            print(f"[Reference] [{n}] is in the list but never cited")
        if ref_ok:
            print(f"[Reference] OK: {len(listed)} listed, cited in order")
        ok &= ref_ok

    bad = particles(body)
    if bad:
        ok = False
        print("[Particle] check these:", ", ".join(bad))
    else:
        print("[Particle] OK")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))

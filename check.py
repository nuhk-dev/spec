"""Every requirement has one identifier, and every reference points at one."""
import glob, re, sys
text = "".join(open(f).read() for f in sorted(glob.glob("*.md")))
ids = re.findall(r"^### (NUHK-[A-Z]+-\d{3}) ", text, re.M)
bad = sorted({i for i in ids if ids.count(i) > 1}), sorted(set(re.findall(r"NUHK-[A-Z]+-\d{3}", text)) - set(ids))
links = [l for l in re.findall(r"\]\(([^)#:]+\.md)\)", text) if l not in glob.glob("*.md")]
print(len(ids), "requirements; repeated", bad[0], "; unknown", bad[1], "; broken links", links)
sys.exit(bool(bad[0] or bad[1] or links or len(ids) < 100))

line = "BTC falls tomorrow to $44,500 as the Fed's Dec 9 decision revives rate-hike fears and spot ETF outflows resume after Monday's bounce, invalidated by a daily close above $48,413."
assert 1 <= len(line) <= 400, len(line)
assert "BTC" in line and "tomorrow" in line and "$" in line
print(f"chars={len(line)}")
open("/output/entry.txt", "w", encoding="utf-8").write(line)
print("wrote /output/entry.txt")

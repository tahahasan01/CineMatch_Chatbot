with open('app.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    
triple_quote_count = 0
for i, line in enumerate(lines, 1):
    count = line.count('"""')
    triple_quote_count += count
    if count > 0:
        status = "ODD" if triple_quote_count % 2 != 0 else "even"
        print(f"Line {i:4d}: {status:4s} ({triple_quote_count:2d} total) | {line.rstrip()[:70]}")
        
print(f"\nTotal: {triple_quote_count} triple-quotes")
if triple_quote_count % 2 != 0:
    print("⚠️ SYNTAX ERROR: Unclosed docstring detected!")

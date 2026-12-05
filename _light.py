# -*- coding: utf-8 -*-
import io, re
s = io.open('index.html', encoding='utf-8').read()

# ---------- 1. 重写色板：白纸 + 朱红 ----------
old_root = re.search(r':root\{\n  /\* 表面.*?\n\}\n', s, re.S)
assert old_root, ':root not found'
new_root = ''':root{
  /* 表面：纸白，微微偏暖，不用纯白刺眼 */
  --bg:#fdfcfa;
  --bg-2:#ffffff;
  --panel:#ffffff;
  --panel-2:#faf8f4;
  --panel-3:#f4f1eb;
  /* 描边：全部走朱红淡调 */
  --line:rgba(198,47,40,.18);
  --line-2:rgba(198,47,40,.34);
  --text:#1d1915;
  --text-2:#5b534a;
  --text-3:#8a8175;
  /* 唯一强调色：朱红（沿用旧变量名，避免全站改名） */
  --gold:#c62f28;
  --gold-dim:#9c231e;
  --gold-bg:rgba(198,47,40,.07);
  /* 语义：红涨绿跌 */
  --gain:#c62f28;
  --loss:#0e7a55;
  --err:#c62f28;
  --color-bg:var(--bg);
  --color-surface:var(--panel);
  --color-surface-2:var(--panel-2);
  --color-text:var(--text);
  --color-muted:var(--text-2);
  --color-accent:var(--gold);
  --color-accent-deep:var(--gold-dim);
  --color-primary:var(--gold);
  --color-line:var(--line);
  --color-line-strong:var(--line-2);
  /* 系统 */
  --radius:2px; --radius-lg:3px;
  --space-1:4px; --space-2:8px; --space-3:16px; --space-4:24px; --space-5:40px; --space-6:64px;
  --shadow-1:0 1px 2px rgba(40,26,20,.05);
  --shadow-2:0 6px 20px rgba(40,26,20,.07);
  --shadow-3:0 18px 48px rgba(40,26,20,.11);
  --ease-out:cubic-bezier(.16,1,.3,1);
  --dur-fast:140ms; --dur-base:280ms; --dur-slow:520ms;
  --font-display:"Archivo","Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif;
  --font-mono:"JetBrains Mono","IBM Plex Mono",ui-monospace,"Cascadia Mono",Consolas,monospace;
  --font-serif:"Noto Serif SC","Songti SC","SimSun",serif;
  --font-body:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif;
}
'''
s = s[:old_root.start()] + new_root + s[old_root.end():]

pairs = [
  # 底部暖光 / 顶部晕光：金 → 朱红淡调
  ('linear-gradient(to top,rgba(216,169,78,.05),rgba(216,169,78,.012) 42%,transparent 100%)',
   'linear-gradient(to top,rgba(198,47,40,.045),rgba(198,47,40,.01) 42%,transparent 100%)'),
  ('radial-gradient(72rem 34rem at 50% -16%,rgba(216,169,78,.055),transparent 70%)',
   'radial-gradient(72rem 34rem at 50% -16%,rgba(198,47,40,.05),transparent 70%)'),
  # 深色底假设下用白色发丝线，改朱红淡线
  ('border-bottom:1px solid rgba(255,255,255,.055)','border-bottom:1px solid rgba(198,47,40,.13)'),
  ('stroke:rgba(255,255,255,.055)','stroke:rgba(198,47,40,.14)'),
  # 底纹与浮钱：金色线描 → 朱红
  ("%23d8a94e","%23c62f28"),
  ('stroke="#d8a94e"','stroke="#c62f28"'),
  # 演示柱图
  ('fill="rgba(216,169,78,.13)"','fill="rgba(198,47,40,.10)"'),
  # 多标的曲线配色：金色改红，浅灰改深灰以便白底可见
  ('var COLORS = ["#d8a94e","#4f9fd8","#9b7fd4","#4fc3a1","#e0715f","#c9c4b8","#7f8fa6","#b8874f"];',
   'var COLORS = ["#c62f28","#1f6f9e","#7a5aa8","#0e7a55","#b8551c","#6b6257","#4a5b70","#8c5a2b"];'),
]
for a, b in pairs:
    n = s.count(a)
    s = s.replace(a, b)
    print('%-46s x%d' % (a[:46].replace('\n',' '), n))

# 白底上底纹/浮钱要更淡，否则像污渍
s = s.replace('  opacity:.09;\n  animation:coinDrift', '  opacity:.10;\n  animation:coinDrift')
io.open('index.html','w',encoding='utf-8').write(s)
print('done, size', len(s))

#!/usr/bin/env python3
"""Build neofetch-style profile SVGs (dark + light) from ASCII art + info lines."""
import html
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root

# ---- ASCII art -------------------------------------------------------------
art = subprocess.run(
    ["python3", os.path.join(ROOT, "tools", "ascii_gen.py"),
     "50", "0.16", "0.84", "0.02", "0.98", "1.6", "110"],
    capture_output=True, text=True).stdout.split("\n")
# trim blank lines, dedent, and re-center horizontally
while art and not art[0].strip():
    art.pop(0)
while art and not art[-1].strip():
    art.pop()
lead = min(len(l) - len(l.lstrip()) for l in art if l.strip())
art = [l[lead:] for l in art]
art_w = max(len(l) for l in art)

ART_W = 52   # art column width incl. gap
INFO_W = 62  # info column width

# ---- info column -----------------------------------------------------------
# each entry: list of (text, class) segments; None = blank line
K, V, D, T, L, G = "key", "val", "dim", "title", "link", "grn"

def kv(key, value, vcls=V):
    """'. Key: .... value' with dot leaders right-aligning the value."""
    left = f". {key}: "
    ndots = INFO_W - len(left) - len(value) - 2
    if ndots < 2:
        return [(". ", D), (key + ":", K), (" ", D), (value, vcls)]
    return [(". ", D), (key + ":", K), (" " + "." * ndots + " ", D), (value, vcls)]

def section(name):
    bar = "─" * (INFO_W - len(name) - 4)
    return [("- ", D), (name + " ", K), (bar + "-", D)]

info = [
    [("filip", T), ("@", D), ("ast3rix-ai", T)],
    [("─" * INFO_W, D)],
    kv("OS", "macOS, Windows, Linux"),
    kv("Host", "Filip Ronaj, Bratislava, Slovakia"),
    kv("Kernel", "AI Creative Technologist"),
    kv("Role", "AI Video Specialist @ TV Markíza"),
    kv("Uptime", "on GitHub since May 2025"),
    kv("Shell", "Claude Code"),
    kv("Engine", "ComfyUI, custom nodes, local generation"),
    None,
    kv("Languages.Programming", "Python, TypeScript, Rust"),
    kv("Languages.Computer", "HTML, CSS, JSON, YAML"),
    kv("Languages.Real", "Slovak, English, Czech"),
    None,
    kv("Focus.Media", "AI video, consistent AI characters"),
    kv("Focus.Systems", "Multi-agent systems, MCP, automation"),
    kv("Focus.Film", "Directing, camera, editing"),
    None,
    section("Projects"),
    kv("cutword", "Edit video by deleting words"),
    kv("afterword", "Local-first AI meeting notes"),
    None,
    section("Contact"),
    kv("Web", "filipronaj.com", L),
    kv("Email.Business", "ronaj.business@gmail.com", L),
    kv("LinkedIn", "linkedin.com/in/filipronaj-ai", L),
    kv("GitHub", "github.com/ast3rix-ai", L),
    None,
    section("GitHub Stats"),
    kv("Repos", "3 public | Gists: 3 | Followers: 2", G),
]

# ---- themes ----------------------------------------------------------------
THEMES = {
    "dark_mode": dict(bg="#0d1117", border="#30363d", art="#8b949e",
                      key="#ffa657", val="#e6edf3", dim="#484f58",
                      title="#39c5cf", link="#58a6ff", grn="#3fb950"),
    "light_mode": dict(bg="#ffffff", border="#d0d7de", art="#57606a",
                       key="#953800", val="#1f2328", dim="#a8b1bb",
                       title="#1b7c83", link="#0969da", grn="#1a7f37"),
}

CHAR_W, LINE_H, FS = 7.8, 17, 13
PAD_X, PAD_Y = 22, 26
n_rows = max(len(art), len(info))
width = int(PAD_X * 2 + (ART_W + INFO_W) * CHAR_W)
height = int(PAD_Y * 2 + n_rows * LINE_H)
art_top = (n_rows - len(art)) // 2   # vertically center the art
info_top = (n_rows - len(info)) // 2
art_x = PAD_X + int(((ART_W - 2 - art_w) / 2) * CHAR_W)  # center art in its column

for name, c in THEMES.items():
    out = []
    out.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
               f'viewBox="0 0 {width} {height}" font-family="\'SFMono-Regular\',Consolas,'
               f'\'Liberation Mono\',Menlo,monospace" font-size="{FS}px">')
    out.append(f'<rect width="{width}" height="{height}" rx="8" fill="{c["bg"]}" '
               f'stroke="{c["border"]}" stroke-width="1"/>')
    out.append(f'<style>.key{{fill:{c["key"]};font-weight:600}}.val{{fill:{c["val"]}}}'
               f'.dim{{fill:{c["dim"]}}}.title{{fill:{c["title"]};font-weight:700}}'
               f'.link{{fill:{c["link"]}}}.grn{{fill:{c["grn"]}}}.art{{fill:{c["art"]}}}</style>')
    # art column
    for i, line in enumerate(art):
        if not line.strip():
            continue
        y = PAD_Y + (art_top + i + 1) * LINE_H - 4
        out.append(f'<text class="art" x="{art_x}" y="{y}" xml:space="preserve">'
                   f'{html.escape(line)}</text>')
    # info column
    ix = PAD_X + ART_W * CHAR_W
    for i, segs in enumerate(info):
        if segs is None:
            continue
        y = PAD_Y + (info_top + i + 1) * LINE_H - 4
        spans = "".join(f'<tspan class="{cls}">{html.escape(txt)}</tspan>' for txt, cls in segs)
        out.append(f'<text x="{ix}" y="{y}" xml:space="preserve">{spans}</text>')
    out.append("</svg>")
    with open(os.path.join(ROOT, f"{name}.svg"), "w") as f:
        f.write("\n".join(out))
    print(f"wrote {name}.svg ({width}x{height})")

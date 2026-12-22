import sys
THEMES = {
 'dark':  dict(bg='#0d1117', panel='#161b22', line='#30363d', ink='#e6edf3', mute='#8b949e', ok='#3fb950', run='#d29922', acc='#58a6ff', chip='#21262d'),
 'light': dict(bg='#ffffff', panel='#f6f8fa', line='#d0d7de', ink='#1f2328', mute='#59636e', ok='#1a7f37', run='#9a6700', acc='#0969da', chip='#eaeef2'),
}
JOBS = [
 ('mainframe', '5y+', ['COBOL · DB2 · JCL', 'z/OS · CICS · MQ'], 'ok'),
 ('devops', 'since 2021', ['Terraform · Ansible', 'Jenkins · GitLab CI'], 'ok'),
 ('modernize', 'since 2025', ['COBOL → Java', 'DB2/IDMS → Postgres'], 'ok'),
 ('ai-agents', 'since 2026', ['multi-agent · MCP', 'RAG · evals'], 'ok'),
 ('next', 'running', ['modernization &', 'AI automation roles'], 'run'),
]
def card(t):
    W, H = 880, 400
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">',
         '<style>.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}'
         '@keyframes spin{to{transform:rotate(360deg)}}.spin{transform-box:fill-box;transform-origin:center;animation:spin 1.6s linear infinite}'
         '@keyframes flow{to{stroke-dashoffset:-20}}.flow{animation:flow 1.2s linear infinite}'
         '@media (prefers-reduced-motion:reduce){.spin,.flow{animation:none}}</style>',
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>',
         # header bar
         f'<path d="M0.5 12.5a12 12 0 0 1 12-12h{W-25}a12 12 0 0 1 12 12v40h-{W-1}z" fill="{t["panel"]}"/>',
         f'<line x1="0" y1="52.5" x2="{W}" y2="52.5" stroke="{t["line"]}"/>',
         f'<circle cx="28" cy="27" r="8" fill="none" stroke="{t["run"]}" stroke-width="2.5" stroke-dasharray="30 20" class="spin"/>',
         f'<text x="46" y="32" font-size="15" fill="{t["ink"]}" font-weight="600">career.yml</text>',
         f'<text x="136" y="32" font-size="14" fill="{t["mute"]}">· run #2026 · branch <tspan class="mono" fill="{t["acc"]}">main</tspan> · in progress</text>',
         f'<text x="{W-24}" y="32" font-size="13" fill="{t["mute"]}" text-anchor="end" class="mono">github.com/DaveKadziola</text>',
         # title
         f'<text x="32" y="98" font-size="30" font-weight="700" fill="{t["ink"]}">Dawid Kądzioła</text>',
         f'<text x="32" y="128" font-size="18" fill="{t["ink"]}">Mainframe Modernization &amp; AI Automation Engineer</text>',
         f'<text x="32" y="154" font-size="14.5" fill="{t["mute"]}">COBOL → Java &amp; cloud <tspan fill="{t["acc"]}">·</tspan> automation you can verify <tspan fill="{t["acc"]}">·</tspan> AI agents for the team</text>',
    ]
    # job graph
    bw, bh, gap, x0, y0 = 146, 112, 17.5, 32, 190
    for i, (name, dur, lines, st) in enumerate(JOBS):
        x = x0 + i * (bw + gap)
        if i:
            px = x - gap
            cls = ' class="flow" stroke-dasharray="4 6"' if st == 'run' else ''
            o.append(f'<line x1="{px}" y1="{y0+28}" x2="{x}" y2="{y0+28}" stroke="{t["line"] if st!="run" else t["run"]}" stroke-width="2"{cls}/>')
        o.append(f'<rect x="{x+0.5}" y="{y0+0.5}" width="{bw}" height="{bh}" rx="9" fill="{t["panel"]}" stroke="{t["run"] if st=="run" else t["line"]}"/>')
        cx, cy = x + 22, y0 + 28
        if st == 'ok':
            o.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{t["ok"]}"/><path d="M{cx-4.5} {cy} l3 3 l6 -6.5" fill="none" stroke="{t["bg"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="none" stroke="{t["run"]}" stroke-width="2.5" stroke-dasharray="30 20" class="spin"/>')
        o.append(f'<text x="{x+38}" y="{cy+5}" font-size="15" font-weight="600" fill="{t["ink"]}" class="mono">{name}</text>')
        o.append(f'<text x="{x+38}" y="{cy+24}" font-size="12" fill="{t["run"] if st=="run" else t["mute"]}">{dur}</text>')
        for j, l in enumerate(lines):
            o.append(f'<text x="{x+16}" y="{y0+80+j*18}" font-size="13" fill="{t["ink"]}">{l.replace("&","&amp;")}</text>')
    # artifacts strip
    ay = 332
    o.append(f'<text x="32" y="{ay}" font-size="12.5" fill="{t["mute"]}" letter-spacing="0.4">ARTIFACTS</text>')
    arts = [('homelab', '140+ releases, restores proven'), ('grocery', 'voice AI + MCP, $0.0036/turn'), ('distill', 'cited notes in 3 languages')]
    cw = (W - 64 - 20) / 3
    for i, (name, desc) in enumerate(arts):
        x = 32 + i * (cw + 10)
        o.append(f'<rect x="{x:.1f}" y="{ay+12}" width="{cw:.1f}" height="30" rx="15" fill="{t["chip"]}" stroke="{t["line"]}"/>')
        o.append(f'<text x="{x+14:.1f}" y="{ay+32}" font-size="13"><tspan class="mono" font-weight="600" fill="{t["acc"]}">{name}</tspan><tspan fill="{t["ink"]}">  {desc}</tspan></text>')
    o.append('</svg>')
    return '\n'.join(o)
for k, t in THEMES.items():
    open(f'assets/career-{k}.svg', 'w').write(card(t))

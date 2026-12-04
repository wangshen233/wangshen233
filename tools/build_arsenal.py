"""Hardcore Reverse-Engineering & Telemetry SVG Arsenal for wangshen233's GitHub Profile.

Generates 4 dual-theme (dark/light, STRICTLY 0% DARK BLUE) animated SVGs:
  1. assets/protocol-scope-{dark,light}.svg   — TLS 1.3 JA4 / HTTP2 Hex Dissector & Rust VM Scope
  2. assets/telemetry-matrix-{dark,light}.svg — 360° Commit Radar + Live Pulse + Polyglot Bar + 6-Axis Astrolabe
  3. assets/star-galaxy-chart-{dark,light}.svg — Self-hosted Neon Star Growth Chart (replaces star-history.com)
  4. assets/crackme-pass-{dark,light}.svg     — Holographic Root Clearance Pass unlocked in README CrackMe (0xE9 = 233)
"""

from __future__ import annotations

import html
import math
import xml.etree.ElementTree as ET
from pathlib import Path

from build_fun import ASSETS, MINCHO, MONO, SANS, THEMES

DEFAULT_EVENTS = [
    {"date": "12.03", "kind": "STAR", "repo": "sentinel-rs", "detail": "Rust 36-Op VM · 突破 ★20 / ⑂20", "color": "orchid"},
    {"date": "12.02", "kind": "SYNC", "repo": "appleservices-family", "detail": "iCloud 纯协议工作流 · ★88 / ⑂130", "color": "coral"},
    {"date": "12.01", "kind": "STAR", "repo": "turb-gpt-free-register", "detail": "六路代理池自动工坊 · ★96 / ⑂84", "color": "amber"},
    {"date": "11.29", "kind": "PUSH", "repo": "turb-register-public", "detail": "IMAP/API OTP + AI 画布台 · ★14", "color": "jade"},
    {"date": "11.26", "kind": "SHIP", "repo": "wangshen233.github.io", "detail": "WebGL 卡冈图雅黑洞星环站上线", "color": "grad_1"},
]

DEFAULT_LANG_PCTS = [
    ("Python", 64.2, "jade"),
    ("Rust", 13.8, "coral"),
    ("Go / Proto", 11.4, "orchid"),
    ("TS / WebGL", 10.6, "grad_3"),
]

DEFAULT_STAR_SERIES = [
    {
        "slug": "turb",
        "label": "turb-register-oss",
        "color_key": "amber",
        "points": [0, 14, 31, 52, 68, 81, 91, 96],
    },
    {
        "slug": "apple",
        "label": "appleservices-family",
        "color_key": "coral",
        "points": [0, 19, 42, 61, 74, 83, 87, 88],
    },
    {
        "slug": "upi",
        "label": "upi-zero-link",
        "color_key": "jade",
        "points": [0, 8, 22, 39, 53, 62, 67, 69],
    },
    {
        "slug": "sentinel",
        "label": "sentinel-rs",
        "color_key": "orchid",
        "points": [0, 0, 2, 5, 9, 13, 17, 20],
    },
    {
        "slug": "turb_pub",
        "label": "turb-register-public",
        "color_key": "grad_1",
        "points": [0, 0, 1, 4, 7, 10, 12, 14],
    },
]


def _save_svg(path: Path, text: str) -> None:
    ET.fromstring(text.encode("utf-8"))
    path.write_text(text, encoding="utf-8")


# --------------------------------------------------------------------------
# 1. Protocol Packet Dissector, RF Scope & VM Register File
#    assets/protocol-scope-{dark,light}.svg (880 x 272)
# --------------------------------------------------------------------------

def build_protocol_scope() -> None:
    hex_rows = (
        ("0000", "16 03 03 01 3A 01 00 01", "TLS1.3 ClientHello", "grad_3"),
        ("0008", "00 33 00 26 00 24 00 1D", "ext: x25519 keyshare", "orchid"),
        ("0010", "50 52 49 20 2A 20 48 54", "PRI * HTTP/2.0\\r\\n", "jade"),
        ("0018", "00 00 12 04 00 00 00 00", "H2 SETTINGS [0x12]", "grad_2"),
        ("0020", "00 00 84 01 05 00 00 00", "H2 HEADERS  [sid=1]", "grad_1"),
        ("0028", "82 86 84 41 8C F1 E3 C2", "HPACK :200 OK (0.3ms)", "jade"),
    )

    regs = (
        ("RIP", "0x0000_0024 <OP_EMIT>", "grad_1"),
        ("R0 ", "0x8F23_A91C_E044_77D1", "jade"),
        ("R1 ", "0x7C91_B21A_90D3_003F", "orchid"),
        ("R2 ", "0x0000_0000_0000_00E9", "grad_3"),
        ("RSP", "0x7FFF_0010 (1.62 MB)", "sub"),
        ("FLG", "[ ZF=1  CF=0  SIMD=1 ]", "jade"),
    )

    # Smooth continuous wave paths (period = 120px) for CH1 & CH2 oscilloscope
    wave1_pts = []
    wave2_pts = []
    for x in range(0, 385, 4):
        y1 = 46 + math.sin(x * (2 * math.pi / 60.0)) * 16 * (0.65 + 0.35 * math.cos(x * (2 * math.pi / 120.0)))
        y2 = 62 + math.cos(x * (2 * math.pi / 40.0)) * 9
        wave1_pts.append(f"{'M' if x == 0 else 'L'}{x} {y1:.1f}")
        wave2_pts.append(f"{'M' if x == 0 else 'L'}{x} {y2:.1f}")
    w1_d = "".join(wave1_pts)
    w2_d = "".join(wave2_pts)

    for theme_name, t in THEMES.items():
        is_dark = theme_name == "dark"
        pane_bg = "#140b13" if is_dark else "#fff6f9"
        grid_stroke = "#381f30" if is_dark else "#f2d8e2"

        hex_svg = []
        for idx, (off, raw_bytes, comment, ckey) in enumerate(hex_rows):
            ry = 68 + idx * 28
            hex_svg.append(
                f'<g transform="translate(314 {ry})">'
                f'<text x="0" y="13" font-family="{MONO}" font-size="9.3" fill="{t["muted"]}">{off}:</text>'
                f'<text x="34" y="13" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t["ink"]}">{raw_bytes}</text>'
                f'<text x="186" y="13" font-family="{MONO}" font-size="8.8" fill="{t[ckey]}">{comment}</text>'
                f"</g>"
            )

        reg_svg = []
        for idx, (rname, rval, ckey) in enumerate(regs):
            ry = 66 + idx * 26
            reg_svg.append(
                f'<g transform="translate(626 {ry})">'
                f'<rect width="226" height="21" rx="5" fill="{pane_bg}" stroke="{t["border_muted"]}" stroke-width=".9"/>'
                f'<text x="8" y="14" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{t["grad_3"]}">{rname}</text>'
                f'<text x="40" y="14" font-family="{MONO}" font-size="9.5" fill="{t[ckey]}">{html.escape(rval)}</text>'
                f"</g>"
            )

        ja4_pills = (
            ("t13", "TLS1.3", t["jade"], 0),
            ("d1516", "15Ciph/16Ext", t["orchid"], 56),
            ("h2", "ALPN", t["grad_3"], 142),
            ("JA4_OK", "BoringSSL", t["grad_1"], 192),
        )
        ja4_svg = "".join(
            f'<g transform="translate({26 + px} 214)">'
            f'<rect width="{48 if i in (0, 2) else 78}" height="32" rx="7" fill="{pane_bg}" stroke="{col}" stroke-opacity=".45" stroke-width="1"/>'
            f'<text x="{24 if i in (0, 2) else 39}" y="14" text-anchor="middle" font-family="{MONO}" font-size="9.2" font-weight="700" fill="{col}">{code}</text>'
            f'<text x="{24 if i in (0, 2) else 39}" y="26" text-anchor="middle" font-family="{MONO}" font-size="7.6" fill="{t["muted"]}">{sub}</text>'
            f"</g>"
            for i, (code, sub, col, px) in enumerate(ja4_pills)
        )

        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="272" viewBox="0 0 880 272" role="img" aria-labelledby="psTitle psDesc">
  <title id="psTitle">Pure-Protocol Wire Dissector, JA4 Fingerprint &amp; Sentinel VM Scope</title>
  <desc id="psDesc">Real-time oscilloscope waveform, TLS 1.3 JA4 fingerprint anatomy, HTTP/2 wire hex dump, and 64-bit VM registers.</desc>
  <defs>
    <linearGradient id="psBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['card_1']}"/>
      <stop offset=".55" stop-color="{t['card_2']}"/>
      <stop offset="1" stop-color="{t['card_3']}"/>
    </linearGradient>
    <linearGradient id="psBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['jade']}"/>
      <stop offset=".5" stop-color="{t['orchid']}"/>
      <stop offset="1" stop-color="{t['grad_3']}"/>
    </linearGradient>
    <clipPath id="scopeClip"><rect x="26" y="58" width="260" height="104" rx="10"/></clipPath>
    <clipPath id="outerPsClip"><rect width="880" height="272" rx="20"/></clipPath>
  </defs>

  <g clip-path="url(#outerPsClip)">
    <rect width="880" height="272" fill="url(#psBg)"/>
    <rect x="0" y="267" width="880" height="5" fill="url(#psBorder)"/>
  </g>
  <rect x=".75" y=".75" width="878.5" height="270.5" rx="19.25" fill="none" stroke="url(#psBorder)" stroke-opacity=".5" stroke-width="1.3"/>

  <!-- Top Telemetry Header -->
  <circle cx="28" cy="25" r="4" fill="{t['jade']}">
    <animate attributeName="opacity" values="1;.25;1" dur="1.5s" repeatCount="indefinite"/>
  </circle>
  <text x="40" y="29" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['jade']}" letter-spacing=".8">LIVE WIRE DISSECTOR · PURE PROTOCOL &amp; VM REVERSE BENCH</text>
  <text x="854" y="29" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="{t['grad_3']}">SOCK_STREAM · TLS 1.3 · H2 · 0 CHROMIUM PID</text>
  <line x1="20" y1="43" x2="860" y2="43" stroke="{t['border_muted']}" stroke-width="1"/>

  <!-- PANE 1: RF / Socket Handshake Oscilloscope + JA4 Dissector -->
  <rect x="26" y="58" width="260" height="104" rx="10" fill="{pane_bg}" stroke="{t['jade']}" stroke-opacity=".38" stroke-width="1.1"/>
  <g clip-path="url(#scopeClip)">
    <g stroke="{grid_stroke}" stroke-width=".8">
      <line x1="26" y1="84" x2="286" y2="84"/><line x1="26" y1="110" x2="286" y2="110"/><line x1="26" y1="136" x2="286" y2="136"/>
      <line x1="78" y1="58" x2="78" y2="162"/><line x1="130" y1="58" x2="130" y2="162"/><line x1="182" y1="58" x2="182" y2="162"/><line x1="234" y1="58" x2="234" y2="162"/>
    </g>
    <g transform="translate(26 58)">
      <g>
        <path d="{w1_d}" fill="none" stroke="{t['jade']}" stroke-width="2"/>
        <animateTransform attributeName="transform" type="translate" from="0 0" to="-120 0" dur="2.4s" repeatCount="indefinite"/>
      </g>
      <g>
        <path d="{w2_d}" fill="none" stroke="{t['grad_3']}" stroke-width="1.4" opacity=".82"/>
        <animateTransform attributeName="transform" type="translate" from="-120 0" to="0 0" dur="3.2s" repeatCount="indefinite"/>
      </g>
    </g>
    <text x="34" y="72" font-family="{MONO}" font-size="8.2" fill="{t['jade']}">CH1: X25519 ECDHE</text>
    <text x="182" y="72" font-family="{MONO}" font-size="8.2" fill="{t['grad_3']}">CH2: H2 MUX</text>
  </g>

  <text x="26" y="182" font-family="{MONO}" font-size="9" font-weight="700" fill="{t['orchid']}">JA4 = t13d1516h2_8daaf6152771_e5627efa2ab1</text>
  <text x="26" y="198" font-family="{SANS}" font-size="10.5" fill="{t['sub']}">对齐真实浏览器密码套件序与扩展哈希，零无头痕迹：</text>
  {ja4_svg}

  <!-- PANE 2: Live Wire-Level Hex Dump with Stepping Scanline -->
  <rect x="304" y="56" width="298" height="192" rx="12" fill="{pane_bg}" stroke="{t['orchid']}" stroke-opacity=".36" stroke-width="1.1"/>
  <rect x="310" y="66" width="286" height="20" rx="4" fill="{t['orchid']}" opacity=".16">
    <animateTransform attributeName="transform" type="translate" values="0 0;0 28;0 56;0 84;0 112;0 140;0 0" calcMode="discrete" dur="5.4s" repeatCount="indefinite"/>
  </rect>
  {''.join(hex_svg)}
  <text x="314" y="241" font-family="{MONO}" font-size="8.5" fill="{t['muted']}">CAPTURE: 314 bytes · 0 retransmits · ALPN=h2</text>

  <!-- PANE 3: Sentinel-rs 64-Bit Bytecode VM Register File -->
  <rect x="616" y="56" width="246" height="192" rx="12" fill="{pane_bg}" stroke="{t['grad_3']}" stroke-opacity=".4" stroke-width="1.1"/>
  {''.join(reg_svg)}
  <circle cx="630" cy="236" r="3.5" fill="{t['grad_1']}">
    <animate attributeName="opacity" values="1;.3;1" dur="1.2s" repeatCount="indefinite"/>
  </circle>
  <text x="640" y="239.5" font-family="{MONO}" font-size="8.8" font-weight="700" fill="{t['grad_1']}">VM EXEC: 36 OPCODES · 0.19ms</text>
</svg>"""
        _save_svg(ASSETS / f"protocol-scope-{theme_name}.svg", svg)


# --------------------------------------------------------------------------
# 2. 360° Event Radar + Live Repo Pulse + Language Spectrum + 6-Axis Astrolabe
#    assets/telemetry-matrix-{dark,light}.svg (880 x 304)
# --------------------------------------------------------------------------

def build_telemetry_matrix(events: list[dict] | None = None, lang_pcts: list[tuple[str, float, str]] | None = None) -> None:
    ev_list = (events or DEFAULT_EVENTS)[:5]
    while len(ev_list) < 5:
        ev_list.append(DEFAULT_EVENTS[len(ev_list)])
    langs = lang_pcts or DEFAULT_LANG_PCTS

    axes = (
        ("协议逆向", 0.98),
        ("字节码VM", 0.94),
        ("指纹对抗", 0.96),
        ("高并发流", 0.95),
        ("Rust / Go", 0.91),
        ("反爬攻防", 0.95),
    )

    for theme_name, t in THEMES.items():
        is_dark = theme_name == "dark"
        pane_bg = "#140b13" if is_dark else "#fff6f9"

        # 1) Radar blips
        blip_pts = ((-34, -28, t["jade"]), (42, -18, t["grad_3"]), (-18, 44, t["orchid"]), (28, 34, t["grad_1"]), (10, -56, t["coral"]))
        blips_svg = "".join(
            f'<g transform="translate({bx} {by})">'
            f'<circle r="3.4" fill="{bcol}"/>'
            f'<circle r="3.4" fill="none" stroke="{bcol}" stroke-width="1.2">'
            f'<animate attributeName="r" values="3.4;12" dur="2.6s" begin="-{i * .5:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values=".9;0" dur="2.6s" begin="-{i * .5:.1f}s" repeatCount="indefinite"/>'
            f"</circle></g>"
            for i, (bx, by, bcol) in enumerate(blip_pts)
        )

        # 2) Live Event Rows
        ev_rows = []
        for idx, ev in enumerate(ev_list):
            ey = 66 + idx * 30
            col = t.get(ev.get("color", "jade"), t["jade"])
            kind = html.escape(str(ev.get("kind", "PUSH"))[:6])
            repo = html.escape(str(ev.get("repo", "repo"))[:24])
            detail = html.escape(str(ev.get("detail", ""))[:26])
            date_s = html.escape(str(ev.get("date", "12.04"))[:5])
            ev_rows.append(
                f'<g transform="translate(260 {ey})">'
                f'<rect width="332" height="25" rx="7" fill="{pane_bg}" stroke="{col}" stroke-opacity=".28" stroke-width="1"/>'
                f'<rect x="6" y="5" width="38" height="15" rx="4" fill="{col}" fill-opacity=".18"/>'
                f'<text x="25" y="15.5" text-anchor="middle" font-family="{MONO}" font-size="8.2" font-weight="700" fill="{col}">{kind}</text>'
                f'<text x="52" y="16" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{t["ink"]}">{repo}</text>'
                f'<text x="188" y="16" font-family="{SANS}" font-size="9.6" fill="{t["sub"]}">{detail}</text>'
                f'<text x="324" y="16" text-anchor="end" font-family="{MONO}" font-size="8.2" fill="{t["muted"]}">{date_s}</text>'
                f"</g>"
            )

        # 3) Language Spectrum Bar (x=260, y=236, total_w=332)
        bar_w = 332.0
        cur_x = 0.0
        seg_rects = []
        seg_labels = []
        label_xs = (0, 84, 162, 254)
        for idx, (lname, pct, ckey) in enumerate(langs):
            sw = max(18.0, (pct / 100.0) * bar_w)
            if idx == len(langs) - 1:
                sw = max(12.0, bar_w - cur_x)
            col = t.get(ckey, t["jade"])
            seg_rects.append(f'<rect x="{cur_x:.1f}" y="0" width="{max(0.0, sw - 2.5):.1f}" height="12" rx="4" fill="{col}"/>')
            lx = label_xs[idx] if idx < len(label_xs) else idx * 84
            seg_labels.append(
                f'<g transform="translate({lx} 22)">'
                f'<circle cx="4" cy="-3.2" r="3.2" fill="{col}"/>'
                f'<text x="10" y="0" font-family="{MONO}" font-size="8.1" fill="{t["ink"]}">{html.escape(lname)} <tspan fill="{col}" font-weight="700">{pct:.1f}%</tspan></text>'
                f"</g>"
            )
            cur_x += sw

        # 4) 6-Axis Capability Astrolabe (center 736, 172, radius 74)
        acx, acy, ar = 736, 174, 72
        rings_poly = []
        for ring_frac in (0.35, 0.68, 1.0):
            pts = []
            for k in range(6):
                ang = -math.pi / 2 + k * (math.pi / 3)
                pts.append(f"{acx + ar * ring_frac * math.cos(ang):.1f},{acy + ar * ring_frac * math.sin(ang):.1f}")
            rings_poly.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{t["border_muted"]}" stroke-width="1"/>')

        spokes = []
        val_pts = []
        axis_labels = []
        for k, (aname, aval) in enumerate(axes):
            ang = -math.pi / 2 + k * (math.pi / 3)
            ox, oy = acx + ar * math.cos(ang), acy + ar * math.sin(ang)
            vx, vy = acx + ar * aval * math.cos(ang), acy + ar * aval * math.sin(ang)
            lx, ly = acx + (ar + 24) * math.cos(ang), acy + (ar + 18) * math.sin(ang)
            spokes.append(f'<line x1="{acx}" y1="{acy}" x2="{ox:.1f}" y2="{oy:.1f}" stroke="{t["border_muted"]}" stroke-width="1"/>')
            val_pts.append(f"{vx:.1f},{vy:.1f}")
            axis_labels.append(
                f'<text x="{lx:.1f}" y="{ly + 3.5:.1f}" text-anchor="middle" font-family="{SANS}" font-size="9.2" font-weight="600" fill="{t["sub"]}">{aname}</text>'
            )

        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="304" viewBox="0 0 880 304" role="img" aria-labelledby="tmTitle tmDesc">
  <title id="tmTitle">Station 233 · 星际提交扫描雷达 · 语言算力光谱 · 六维战力星盘</title>
  <desc id="tmDesc">360-degree rotating GitHub event radar, live repository pulse feed, language byte spectrum bar, and 6-axis engineering capability astrolabe.</desc>
  <defs>
    <linearGradient id="tmBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['card_1']}"/>
      <stop offset=".5" stop-color="{t['card_2']}"/>
      <stop offset="1" stop-color="{t['card_3']}"/>
    </linearGradient>
    <linearGradient id="radarSweep" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['jade']}" stop-opacity=".48"/>
      <stop offset="1" stop-color="{t['jade']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="polyFill" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['grad_1']}" stop-opacity=".38"/>
      <stop offset=".5" stop-color="{t['orchid']}" stop-opacity=".32"/>
      <stop offset="1" stop-color="{t['jade']}" stop-opacity=".38"/>
    </linearGradient>
    <clipPath id="tmClip"><rect width="880" height="304" rx="20"/></clipPath>
  </defs>

  <g clip-path="url(#tmClip)">
    <rect width="880" height="304" fill="url(#tmBg)"/>
    <rect x="0" y="299" width="880" height="5" fill="url(#polyFill)" opacity="1"/>
  </g>
  <rect x=".75" y=".75" width="878.5" height="302.5" rx="19.25" fill="none" stroke="{t['border_1']}" stroke-width="1.3"/>

  <!-- Header -->
  <text x="24" y="30" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['grad_3']}" letter-spacing=".8">🌠 STAR-RADAR TELEMETRY · POLYGLOT SPECTRUM · 6-AXIS ASTROLABE</text>
  <text x="856" y="30" text-anchor="end" font-family="{MONO}" font-size="9.2" fill="{t['muted']}">AUTO-SYNCED VIA GITHUB API</text>
  <line x1="20" y1="44" x2="860" y2="44" stroke="{t['border_muted']}" stroke-width="1"/>

  <!-- COL 1: 360° Sweeping Commit Radar (cx=132, cy=168, r=84) -->
  <g transform="translate(132 168)">
    <circle r="86" fill="{pane_bg}" stroke="{t['jade']}" stroke-opacity=".38" stroke-width="1.2"/>
    <circle r="60" fill="none" stroke="{t['jade']}" stroke-opacity=".2" stroke-width="1" stroke-dasharray="3 4"/>
    <circle r="34" fill="none" stroke="{t['jade']}" stroke-opacity=".2" stroke-width="1"/>
    <line x1="-86" y1="0" x2="86" y2="0" stroke="{t['jade']}" stroke-opacity=".18" stroke-width="1"/>
    <line x1="0" y1="-86" x2="0" y2="86" stroke="{t['jade']}" stroke-opacity=".18" stroke-width="1"/>

    <!-- Rotating Radar Sweep Sector -->
    <g>
      <path d="M0 0 L0 -85 A85 85 0 0 1 68 -51 Z" fill="url(#radarSweep)"/>
      <line x1="0" y1="0" x2="0" y2="-85" stroke="{t['jade']}" stroke-width="1.8"/>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5s" repeatCount="indefinite"/>
    </g>

    {blips_svg}
    <circle r="3.5" fill="{t['grad_3']}"/>
    <text y="106" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{t['jade']}">SECTOR 233 · ACTIVE PULSE</text>
  </g>

  <!-- COL 2: Live Event Stream + Language Byte Spectrum -->
  {''.join(ev_rows)}
  <g transform="translate(260 226)">
    <text x="0" y="-6" font-family="{MONO}" font-size="8.8" font-weight="700" fill="{t['muted']}">CODEBASE SPECTRUM (PUBLIC SOURCE DISTRIBUTION)</text>
    <g transform="translate(0 2)">
      {''.join(seg_rects)}
      {''.join(seg_labels)}
    </g>
  </g>

  <!-- COL 3: Rotating 6-Axis Capability Astrolabe -->
  <g>
    <circle cx="{acx}" cy="{acy}" r="88" fill="none" stroke="{t['grad_3']}" stroke-opacity=".32" stroke-width="1.1" stroke-dasharray="4 6">
      <animateTransform attributeName="transform" type="rotate" from="360 {acx} {acy}" to="0 {acx} {acy}" dur="26s" repeatCount="indefinite"/>
    </circle>
    {''.join(rings_poly)}
    {''.join(spokes)}
    <polygon points="{' '.join(val_pts)}" fill="url(#polyFill)" stroke="{t['grad_1']}" stroke-width="1.8"/>
    {''.join(f'<circle cx="{pt.split(",")[0]}" cy="{pt.split(",")[1]}" r="3.2" fill="{t["grad_3"]}"/>' for pt in val_pts)}
    {''.join(axis_labels)}
  </g>
</svg>"""
        _save_svg(ASSETS / f"telemetry-matrix-{theme_name}.svg", svg)


# --------------------------------------------------------------------------
# 3. Self-Hosted Neon Star Growth Galaxy Chart (Replaces star-history.com!)
#    assets/star-galaxy-chart-{dark,light}.svg (880 x 284)
# --------------------------------------------------------------------------

def _smooth_svg_curve(coords: list[tuple[float, float]]) -> str:
    if not coords:
        return ""
    d = [f"M{coords[0][0]:.1f} {coords[0][1]:.1f}"]
    for i in range(1, len(coords)):
        x0, y0 = coords[i - 1]
        x1, y1 = coords[i]
        cx = (x0 + x1) / 2.0
        d.append(f"C{cx:.1f} {y0:.1f} {cx:.1f} {y1:.1f} {x1:.1f} {y1:.1f}")
    return "".join(d)


def build_star_galaxy_chart(series_list: list[dict] | None = None, x_labels: list[str] | None = None) -> None:
    series = series_list or DEFAULT_STAR_SERIES
    labels = x_labels or ["2025.06", "2025.09", "2025.12", "2026.03", "2026.06", "2026.09", "2026.11", "NOW"]

    max_val = max(10, max(max(s["points"]) for s in series))
    y_ceil = int(math.ceil(max_val / 20.0) * 20)

    gx0, gy0, gw, gh = 58.0, 58.0, 566.0, 186.0

    for theme_name, t in THEMES.items():
        is_dark = theme_name == "dark"
        pane_bg = "#140b13" if is_dark else "#fff7fa"
        grid_col = "#361e2e" if is_dark else "#f0d6e0"

        h_lines = []
        for step_i in range(5):
            val = int(round((y_ceil * step_i) / 4))
            yy = gy0 + gh - (gh * step_i) / 4.0
            h_lines.append(
                f'<line x1="{gx0}" y1="{yy:.1f}" x2="{gx0 + gw}" y2="{yy:.1f}" stroke="{grid_col}" stroke-width="1" stroke-dasharray="3 4"/>'
                f'<text x="{gx0 - 10}" y="{yy + 3.5:.1f}" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t["muted"]}">{val}</text>'
            )

        x_ticks = []
        n_pts = len(labels)
        for idx, lb in enumerate(labels):
            xx = gx0 + (gw * idx) / max(1, n_pts - 1)
            x_ticks.append(
                f'<text x="{xx:.1f}" y="{gy0 + gh + 20}" text-anchor="middle" font-family="{MONO}" font-size="8.8" fill="{t["muted"]}">{html.escape(lb)}</text>'
            )

        curves_svg = []
        legend_svg = []
        total_top5 = sum(s["points"][-1] for s in series)

        for idx, s in enumerate(series):
            col = t.get(s["color_key"], t["grad_1"])
            pts = s["points"]
            coords = [
                (
                    gx0 + (gw * i) / max(1, len(pts) - 1),
                    gy0 + gh - (gh * (v / max(1.0, float(y_ceil)))),
                )
                for i, v in enumerate(pts)
            ]
            path_d = _smooth_svg_curve(coords)
            end_x, end_y = coords[-1]
            cur_stars = pts[-1]

            curves_svg.append(
                f'<path d="{path_d}" fill="none" stroke="{col}" stroke-width="5" opacity=".18"/>'
                f'<path d="{path_d}" fill="none" stroke="{col}" stroke-width="2.3" stroke-linecap="round"/>'
                f'<circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="4" fill="{col}">'
                f'<animate attributeName="r" values="3.5;6;3.5" dur="{2.0 + idx * .3:.1f}s" repeatCount="indefinite"/>'
                f"</circle>"
            )

            ly = 68 + idx * 36
            legend_svg.append(
                f'<g transform="translate(642 {ly})">'
                f'<rect width="216" height="29" rx="8" fill="{pane_bg}" stroke="{col}" stroke-opacity=".38" stroke-width="1"/>'
                f'<circle cx="12" cy="14.5" r="4" fill="{col}"/>'
                f'<text x="22" y="18" font-family="{MONO}" font-size="8.8" font-weight="600" fill="{t["ink"]}">{html.escape(s["label"][:22])}</text>'
                f'<text x="206" y="18" text-anchor="end" font-family="{MONO}" font-size="9.8" font-weight="700" fill="{col}">★{cur_stars}</text>'
                f"</g>"
            )

        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="284" viewBox="0 0 880 284" role="img" aria-labelledby="sgTitle sgDesc">
  <title id="sgTitle">Station 233 · 茜色银河 Star 增长星图</title>
  <desc id="sgDesc">Neon sunset-galaxy star growth trajectories across flagship open-source repositories.</desc>
  <defs>
    <linearGradient id="sgBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['card_1']}"/>
      <stop offset="1" stop-color="{t['card_2']}"/>
    </linearGradient>
    <clipPath id="sgClip"><rect width="880" height="284" rx="20"/></clipPath>
  </defs>

  <g clip-path="url(#sgClip)">
    <rect width="880" height="284" fill="url(#sgBg)"/>
  </g>
  <rect x=".75" y=".75" width="878.5" height="282.5" rx="19.25" fill="none" stroke="{t['border_1']}" stroke-width="1.3"/>

  <text x="24" y="30" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t['grad_1']}" letter-spacing=".8">📈 CONSTELLATION STAR TRAJECTORY · 核心仓库星光增长曲线</text>
  <text x="856" y="30" text-anchor="end" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{t['grad_3']}">FLAGSHIP SUM · ★ {total_top5}+</text>
  <line x1="20" y1="43" x2="860" y2="43" stroke="{t['border_muted']}" stroke-width="1"/>

  <rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" rx="10" fill="{pane_bg}" stroke="{t['border_muted']}" stroke-width="1"/>
  {''.join(h_lines)}
  {''.join(x_ticks)}
  {''.join(curves_svg)}
  {''.join(legend_svg)}
</svg>"""
        _save_svg(ASSETS / f"star-galaxy-chart-{theme_name}.svg", svg)


# --------------------------------------------------------------------------
# 4. CrackMe-0xE9 (233) Unlocked Root Clearance Pass SVG
#    assets/crackme-pass-{dark,light}.svg (780 x 168)
# --------------------------------------------------------------------------

def build_crackme_pass() -> None:
    for theme_name, t in THEMES.items():
        is_dark = theme_name == "dark"
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="780" height="168" viewBox="0 0 780 168" role="img" aria-labelledby="cpTitle cpDesc">
  <title id="cpTitle">STATION 233 · ROOT CLEARANCE PASS (0xE9 == 233)</title>
  <desc id="cpDesc">Unlocked reverse-engineering boarding pass when Key = 0xE9 (233 decimal) satisfies 0xCA XOR 0xE9 == 0x23.</desc>
  <defs>
    <linearGradient id="passBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{'#1f101d' if is_dark else '#fff8fa'}"/>
      <stop offset=".55" stop-color="{'#2e1628' if is_dark else '#fdf0f6'}"/>
      <stop offset="1" stop-color="{'#251b1a' if is_dark else '#fff5ea'}"/>
    </linearGradient>
    <linearGradient id="passGold" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['jade']}"/>
      <stop offset=".5" stop-color="{t['grad_3']}"/>
      <stop offset="1" stop-color="{t['grad_1']}"/>
    </linearGradient>
  </defs>

  <rect x="2" y="2" width="776" height="164" rx="18" fill="url(#passBg)" stroke="url(#passGold)" stroke-width="2"/>
  <line x1="568" y1="12" x2="568" y2="156" stroke="{t['grad_3']}" stroke-width="1.4" stroke-dasharray="6 5" opacity=".6"/>
  <circle cx="568" cy="2" r="9" fill="{'#0d1117' if is_dark else '#ffffff'}"/>
  <circle cx="568" cy="166" r="9" fill="{'#0d1117' if is_dark else '#ffffff'}"/>

  <!-- Left Main Ticket Body -->
  <rect x="24" y="22" width="166" height="22" rx="6" fill="{t['jade']}" fill-opacity=".18" stroke="{t['jade']}" stroke-width="1"/>
  <text x="107" y="37" text-anchor="middle" font-family="{MONO}" font-size="9.8" font-weight="700" fill="{t['jade']}">✓ ZF=1 · KEY 0xE9 = 233</text>

  <text x="202" y="37" font-family="{MONO}" font-size="9.5" fill="{t['grad_3']}">0xAC ROL 4 = 0xCA  │  0xCA ^ 0xE9 = 0x23</text>

  <text x="24" y="76" font-family="{MINCHO}" font-size="22" font-weight="700" fill="{t['ink']}">233系 · 逆向特等舱终极通行证</text>
  <text x="24" y="103" font-family="{SANS}" font-size="11.8" fill="{t['sub']}">恭喜秒杀字节码校验！0xE9 十进制即 233 · 欢迎交流纯协议逆向、Rust 虚拟机与高并发架构。</text>

  <text x="24" y="138" font-family="{MONO}" font-size="10.5" fill="{t['orchid']}">● GITHUB: @wangshen233</text>
  <text x="218" y="138" font-family="{MONO}" font-size="10.5" fill="{t['grad_1']}">● HORIZON CLI: wangshen233.github.io (按 ` 键开终端)</text>

  <!-- Right Rotating Astrolabe Stamp Stub -->
  <g transform="translate(674 84)">
    <g>
      <circle r="52" fill="none" stroke="{t['grad_3']}" stroke-width="1.5" stroke-dasharray="5 4"/>
      <polygon points="0,-42 10,-10 42,0 10,10 0,42 -10,10 -42,0 -10,-10" fill="none" stroke="{t['grad_1']}" stroke-width="1.3" opacity=".75"/>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
    </g>
    <text y="-4" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="800" fill="{t['grad_3']}">0xE9</text>
    <text y="14" text-anchor="middle" font-family="{MONO}" font-size="9.2" font-weight="700" fill="{t['jade']}">PASS #233</text>
  </g>
</svg>"""
        _save_svg(ASSETS / f"crackme-pass-{theme_name}.svg", svg)


def build_arsenal_all(
    events: list[dict] | None = None,
    lang_pcts: list[tuple[str, float, str]] | None = None,
    star_series: list[dict] | None = None,
    star_labels: list[str] | None = None,
) -> None:
    build_protocol_scope()
    build_telemetry_matrix(events, lang_pcts)
    build_star_galaxy_chart(star_series, star_labels)
    build_crackme_pass()


if __name__ == "__main__":
    build_arsenal_all()
    for fn in (
        "protocol-scope-dark.svg",
        "telemetry-matrix-dark.svg",
        "star-galaxy-chart-dark.svg",
        "crackme-pass-dark.svg",
    ):
        print(fn, f"{(ASSETS / fn).stat().st_size:,} bytes")

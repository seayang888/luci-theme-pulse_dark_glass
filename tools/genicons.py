#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成统一线性图标集（mask 形式）并写进 src/pulse.css 的 ICONS 区段。"""
import base64
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(REPO, "src", "pulse.css")

# 24x24 线性图标定义（stroke 1.7）
ICONS = {
    "net": '<circle cx="12" cy="10.4" r="2.4"/><path d="M12 12.8v4M8.4 21h7.2"/><path d="M8.6 5.6a5 5 0 0 1 6.8 0"/><path d="M5.6 2.6a9.4 9.4 0 0 1 12.8 0"/>',
    "status": '<path d="M3 12h4l2.2-6 3.6 12 2.4-6h5.8"/>',
    "dashboard": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="3.5" width="7" height="4.6" rx="1.4"/><rect x="13.5" y="11" width="7" height="9.5" rx="1.6"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.6"/>',
    "compass": '<circle cx="12" cy="12" r="8.6"/><path d="M15.2 8.8l-2 4.6-4.6 2 2-4.6z"/>',
    "shield": '<path d="M12 3.2l7 2.9v5.4c0 4.4-2.9 7.4-7 8.9-4.1-1.5-7-4.5-7-8.9V6.1z"/>',
    "log": '<path d="M6 3.6h8l4 4v12.8H6z"/><path d="M13.8 3.6v4.2h4.2"/><path d="M9 12.6h6M9 16h4.4"/>',
    "cpu": '<rect x="6.2" y="6.2" width="11.6" height="11.6" rx="2"/><rect x="9.6" y="9.6" width="4.8" height="4.8" rx="1"/><path d="M9.6 3.2v3M14.4 3.2v3M9.6 17.8v3M14.4 17.8v3M3.2 9.6h3M3.2 14.4h3M17.8 9.6h3M17.8 14.4h3"/>',
    "trend": '<path d="M3.4 17.2l5.2-5.4 3.2 3.1 6.6-7.3"/><path d="M14.6 7.6h4.6v4.6"/>',
    "gear": '<path d="M10.3 3.4h3.4l.5 2.2 1.9.8 1.9-1.2 2.4 2.4-1.2 1.9.8 1.9 2.2.5v3.4l-2.2.5-.8 1.9 1.2 1.9-2.4 2.4-1.9-1.2-1.9.8-.5 2.2h-3.4l-.5-2.2-1.9-.8-1.9 1.2-2.4-2.4 1.2-1.9-.8-1.9-2.2-.5v-3.4l2.2-.5.8-1.9-1.2-1.9 2.4-2.4 1.9 1.2 1.9-.8z"/><circle cx="12" cy="12" r="2.7"/>',
    "key": '<circle cx="8.4" cy="15.6" r="3.6"/><path d="M11 13l8-8"/><path d="M16.4 4.8l2.6 2.6M14.8 6.4l2.6 2.6"/>',
    "box": '<path d="M12 3.2l8 4v9.6l-8 4-8-4V7.2z"/><path d="M4 7.2l8 4 8-4M12 11.2v9.6"/>',
    "play": '<path d="M8.4 5.2l10.2 6.8-10.2 6.8z"/>',
    "clock": '<circle cx="12" cy="12" r="8.6"/><path d="M12 7.4V12l3.4 2.2"/>',
    "disk": '<ellipse cx="12" cy="6.6" rx="7.4" ry="2.7"/><path d="M4.6 6.6v10.8c0 1.5 3.3 2.7 7.4 2.7s7.4-1.2 7.4-2.7V6.6"/><path d="M4.6 12c0 1.5 3.3 2.7 7.4 2.7s7.4-1.2 7.4-2.7"/>',
    "refresh": '<path d="M19.6 12a7.6 7.6 0 1 1-2.2-5.4"/><path d="M20 3.8v5h-5"/>',
    "archive": '<rect x="3.4" y="4" width="17.2" height="4.2" rx="1.2"/><path d="M5.2 8.2v11.2h13.6V8.2"/><path d="M10 12.2h4"/>',
    "folder": '<path d="M3.6 6.6h5.2l2 2.2h9.6v9.6H3.6z"/>',
    "terminal": '<rect x="3.2" y="4.4" width="17.6" height="15.2" rx="2.2"/><path d="M7.2 10l3 2.4-3 2.4M13 15.4h4"/>',
    "apps": '<rect x="3.6" y="3.6" width="6.8" height="6.8" rx="1.8"/><rect x="13.6" y="3.6" width="6.8" height="6.8" rx="1.8"/><rect x="3.6" y="13.6" width="6.8" height="6.8" rx="1.8"/><rect x="13.6" y="13.6" width="6.8" height="6.8" rx="1.8"/>',
    "plug": '<path d="M9 3.2v4.4M15 3.2v4.4"/><path d="M6.2 7.6h11.6v3.2a5.8 5.8 0 0 1-11.6 0z"/><path d="M12 16.6v4.2"/>',
    "globe": '<circle cx="12" cy="12" r="8.6"/><path d="M3.4 12h17.2"/><path d="M12 3.4c2.4 2.4 3.6 5.4 3.6 8.6S14.4 18.2 12 20.6c-2.4-2.4-3.6-5.4-3.6-8.6S9.6 5.8 12 3.4z"/>',
    "nodes": '<circle cx="5.4" cy="6.4" r="2.4"/><circle cx="18.6" cy="8.6" r="2.4"/><circle cx="11" cy="18" r="2.4"/><path d="M7.4 7.6l8.9 1M6.7 8.6l3.4 7.2M17.6 10.8l-5 5"/>',
    "monitor": '<rect x="3" y="4.6" width="18" height="12" rx="2"/><path d="M9 20.6h6M12 16.6v4"/>',
    "search": '<circle cx="10.6" cy="10.6" r="6.4"/><path d="M15.4 15.4l4.6 4.6"/>',
    "wifi": '<path d="M3.4 9.2a13 13 0 0 1 17.2 0"/><path d="M6.6 12.8a8.4 8.4 0 0 1 10.8 0"/><path d="M9.6 16.2a4 4 0 0 1 4.8 0"/><circle cx="12" cy="19.4" r="1"/>',
    "sliders": '<path d="M3.4 8h9.2M17.4 8h3.2M3.4 16h4M12.6 16h8"/><circle cx="15" cy="8" r="2.2"/><circle cx="10" cy="16" r="2.2"/>',
    "lock": '<rect x="4.6" y="10.6" width="14.8" height="9.6" rx="2.2"/><path d="M8 10.6V8a4 4 0 0 1 8 0v2.6"/>',
    "image": '<rect x="3.4" y="4.6" width="17.2" height="14.8" rx="2"/><circle cx="8.6" cy="9.6" r="1.6"/><path d="M4.2 17.4l5.2-4.6 3.6 3 2.8-2.4 4.6 4"/>',
    "tag": '<path d="M11.4 3.8H20v8.6l-8.4 8.4-8.6-8.6z"/><circle cx="16.4" cy="7.6" r="1.2"/>',
    "doc": '<path d="M6 3.6h8l4 4v12.8H6z"/><path d="M13.8 3.6v4.2h4.2"/><path d="M9 13h6M9 16.4h4"/>',
    "type": '<path d="M5 18.4L12 5.2l7 13.2"/><path d="M8.2 13.2h7.6"/>',
    "bolt": '<path d="M13.4 3.2L6 13.6h4.6L10 20.8l7.6-10.6h-4.4z"/>',
    "bulb": '<path d="M9.4 16.8a6.2 6.2 0 1 1 5.2 0z"/><path d="M9.6 19.8h4.8"/>',
    "hash": '<path d="M9.4 4l-2.2 16M17 4l-2.2 16M4.2 9.4h15.6M3.4 15h15.6"/>',
    "palette": '<path d="M12 3.6a8.4 8.4 0 1 0 0 16.8c1.4 0 1.8-1 1.4-2-.5-1.2.4-2.2 1.8-2.2h1.6a3.6 3.6 0 0 0 3.6-3.6C20.4 7 16.6 3.6 12 3.6z"/><circle cx="8.4" cy="9.6" r="1"/><circle cx="12" cy="7.6" r="1"/><circle cx="15.6" cy="9.8" r="1"/>',
    "link": '<path d="M10 14.4l4.2-4.2"/><path d="M8.6 12.2l-1.4 1.4a3.6 3.6 0 0 0 5 5l1.4-1.4"/><path d="M15.4 11.8l1.4-1.4a3.6 3.6 0 0 0-5-5l-1.4 1.4"/>',
    "fan": '<circle cx="12" cy="12" r="8.6"/><path d="M12 3.4V12l5.6 3.2"/>',
    "alert": '<path d="M12 4l8.4 15.2H3.6z"/><path d="M12 9.8v4.4M12 17h.02"/>',
    "leaf": '<path d="M4.4 19.6c0-8.4 5.6-14.4 15-14.4 0 8.8-5.2 14.4-15 14.4z"/><path d="M4.4 19.6L14 10"/>',
    "clipboard": '<rect x="5.6" y="4.6" width="12.8" height="16" rx="2"/><rect x="9.2" y="2.8" width="5.6" height="3.4" rx="1.2"/><path d="M9 11h6M9 14.6h4.4"/>',
    "exit": '<path d="M10 4.6H5v14.8h5"/><path d="M13.6 8.2l3.8 3.8-3.8 3.8"/><path d="M17.4 12H9.4"/>',
    "layers": '<path d="M12 3.4l8.2 4.2-8.2 4.2L3.8 7.6z"/><path d="M3.8 12.2l8.2 4.2 8.2-4.2"/><path d="M3.8 16.6l8.2 4.2 8.2-4.2"/>',
    "pin": '<path d="M12 20.8s6.2-6.6 6.2-11.2A6.2 6.2 0 0 0 5.8 9.6c0 4.6 6.2 11.2 6.2 11.2z"/><circle cx="12" cy="9.6" r="2.4"/>',
    "proxy": '<path d="M12 3.2l7 2.9v5.4c0 4.4-2.9 7.4-7 8.9-4.1-1.5-7-4.5-7-8.9V6.1z"/><path d="M9.4 11.6l2 2 3.4-3.6"/>',
    "container": '<path d="M4.6 8.6h14.8v9.2H4.6z"/><path d="M7.6 8.6V5.4h3v3.2M13.4 8.6V5.4h3v3.2"/>',
    "chart": '<path d="M4.4 19.6V4.4M4.4 19.6h15.2"/><path d="M8.4 16.6V11M12 16.6V7.4M15.6 16.6v-3.4"/>',
}

TEMPLATE = '''/* @@ICONS_START@@ */
/* ---------- 统一线性图标集（1.1.26：替换侧栏 emoji） ---------- */

#topmenu .ci.pulse-ic {
	display: inline-block !important;
	width: 17px !important;
	height: 17px !important;
	font-size: 0 !important;
	line-height: 0 !important;
	color: inherit;
	background-color: transparent;
	-webkit-mask-repeat: no-repeat;
	mask-repeat: no-repeat;
	-webkit-mask-position: center;
	mask-position: center;
	-webkit-mask-size: 17px 17px;
	mask-size: 17px 17px;
	opacity: .78;
	filter: none !important;
	flex: 0 0 17px !important;
}

#topmenu .pulse-group-h .ci.pulse-ic { width: 16px !important; height: 16px !important; flex: 0 0 16px !important; opacity: .7; }
#topmenu .pulse-item > a .ci.pulse-ic { color: rgba(240, 249, 253, .82); }
#topmenu .pulse-item-sub > a .ci.pulse-ic { color: rgba(240, 249, 253, .66); }
#topmenu .pulse-item.active > a .ci.pulse-ic,
#topmenu .pulse-item-sub.active > a .ci.pulse-ic { color: #0d2027; opacity: 1; }
#topmenu .pulse-group-h .ci.pulse-ic { color: rgba(240, 249, 253, .58); }
#topmenu .pulse-group.active > .pulse-group-h .ci.pulse-ic { color: var(--pl-mint); opacity: 1; }

%s
/* @@ICONS_END@@ */
'''


def main():
    rows = []
    for name, body in ICONS.items():
        svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
               "stroke='black' stroke-width='1.7' stroke-linecap='round' stroke-linejoin='round'>"
               + body + "</svg>")
        b64 = base64.b64encode(svg.encode()).decode()
        rows.append(".pulse-ic.ic-%s{background-color:currentColor!important;-webkit-mask-image:url(data:image/svg+xml;base64,%s);mask-image:url(data:image/svg+xml;base64,%s)}"
                    % (name, b64, b64))
    block = TEMPLATE % "\n".join(rows)

    css = open(CSS, encoding="utf-8").read()
    if "@@ICONS_START@@" in css:
        css = re.sub(r"/\* @@ICONS_START@@ \*/.*?/\* @@ICONS_END@@ \*/\n?", block, css, flags=re.S)
    else:
        css = css.rstrip("\n") + "\n\n" + block
    open(CSS, "w", encoding="utf-8").write(css)
    print("icons written: %d" % len(ICONS))


if __name__ == "__main__":
    main()

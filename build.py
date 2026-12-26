"""노선도 생성기: 아래 데이터만 고치고 `python build.py` 실행"""
NAME = "yooshuu"
SUBTITLE = "Big Data Software · Year 1 now open, Year 2 extension planned"

# 번호, 이름, 색, 경로(꺾이는 점만 적으면 모서리는 자동으로 둥글게), 번호표 위치
LINES = {
    "back": ("1", "Backend", "#2F6FED", [(90, 300), (870, 300)], (138, 300)),
    "data": ("2", "Data", "#12A150", [(90, 300), (190, 400), (380, 400), (610, 170), (936, 170)], (936, 170)),
    "sys": ("3", "Infra", "#F07A13", [(90, 300), (90, 500), (130, 540), (842, 540), (882, 500), (882, 300)], (90, 420)),
    "view": ("4", "Frontend", "#8B5CF6", [(66, 170), (470, 170), (680, 380), (790, 380), (870, 300)], (66, 170)),
    "ai": ("5", "AI", "#E5488A", [(400, 455), (828, 455), (858, 425), (858, 300)], (400, 455)),
}
# (이름, x, y, 노선)  역은 선 위에 둔다.
STATIONS = [
    ("C", 178, 300, "back"), ("Java", 238, 300, "back"), ("Spring Boot", 318, 300, "back"),
    ("MyBatis", 404, 300, "back"), ("WebSocket", 735, 300, "back"),
    ("SQL", 220, 400, "data"), ("Oracle", 330, 400, "data"),
    ("Hadoop", 660, 170, "data"), ("Scala", 735, 170, "data"),
    ("Spark", 810, 170, "data"), ("MongoDB", 885, 170, "data"),
    ("Linux", 300, 540, "sys"),
    ("Git", 560, 540, "sys"),
    ("HTML/CSS", 125, 170, "view"), ("JavaScript", 230, 170, "view"),
    ("JSP", 325, 170, "view"), ("Vue.js", 410, 170, "view"),
    ("Flutter", 700, 380, "view"), ("Android", 773, 380, "view"),
    ("Python", 465, 455, "ai"), ("pandas", 595, 455, "ai"),
    ("LangChain", 725, 455, "ai"),
]
# 환승역: (이름, x, y, 이름표 x, 이름표 y, 정렬, 폭)
TRANSFERS = [
    ("Admission", 90, 300, 90, 270, "middle", 28),
    ("MariaDB", 480, 300, 502, 329, "start", 28),
]
# 프로젝트역: (이름, 설명, x, y, 이름표 가운데 x, 이름표 폭, 역 폭)
PROJECTS = [
    ("MOVE:ON", "First Project", 600, 300, 655, 92, 30),
    ("DeunDeun", "Team Project", 870, 300, 870, 98, 52),
]
BOARD = [  # 역, 쓴 기술, 안내 방송
    ("MOVE:ON", "Spring Boot · MyBatis · MariaDB", "Find public sports facilities in Seoul, all in one place"),
    ("DeunDeun", "Android · Spring Boot · MediaPipe", "Disaster drills for people with developmental disabilities"),
    ("SECRET", "Private", "Under construction. Details at the grand opening"),
    ("Year 2", "TBD", "Still deciding where the next line goes"),
]
RIVER = "M20,480 C170,440 250,490 380,497 S620,500 730,425 S800,235 990,235"
THEMES = {
    "light": dict(bg="#FFFFFF", zone="#F7F9FB", ink="#1B2430", sub="#5F6B7A", edge="#D5DBE3", river="#DDEAF6"),
    "dark": dict(bg="#0D1117", zone="#151B23", ink="#F0F3F6", sub="#9AA5B1", edge="#30363D", river="#1B2A3B"),
}


def track(pts, r=14):
    """꺾은선을 모서리가 둥근 SVG 경로로 바꾼다."""
    d = f"M{pts[0][0]},{pts[0][1]}"
    for p, q, n in zip(pts, pts[1:], pts[2:]):
        def near(e):
            k = r / ((e[0] - q[0]) ** 2 + (e[1] - q[1]) ** 2) ** .5
            return f"{q[0] + (e[0] - q[0]) * k:.1f},{q[1] + (e[1] - q[1]) * k:.1f}"
        d += f" L{near(p)} Q{q[0]},{q[1]} {near(n)}"
    return d + f" L{pts[-1][0]},{pts[-1][1]}"


def build(t):
    o = []
    a = o.append

    def text(x, y, s, size=14, fill="ink", w=400, anchor="start", halo=False):
        h = f' stroke="{t["zone"]}" stroke-width="4" stroke-linejoin="round" paint-order="stroke"' if halo else ""
        a(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{t.get(fill, fill)}" text-anchor="{anchor}"{h}>{s}</text>')

    def badge(x, y, n, c, r=11):
        a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{t["zone"]}" stroke-width="2"/>')
        text(x, y + 4.5, n, 13, "#FFFFFF", 700, "middle")

    a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 835" role="img" aria-label="yooshuu tech stack metro map" '
      'font-family="-apple-system,\'Apple SD Gothic Neo\',\'Malgun Gothic\',\'Noto Sans KR\',sans-serif">')
    a(f'<rect x=".5" y=".5" width="999" height="834" rx="16" fill="{t["bg"]}" stroke="{t["edge"]}"/>')
    text(40, 56, f"{NAME} Metro Map", 28, w=700)
    text(40, 84, SUBTITLE, 15, "sub")
    for i, (n, name, c, *_) in enumerate(LINES.values()):
        badge(530 + i * 95, 50, n, c)
        text(546 + i * 95, 55, name, 14)
    # 지도 바탕과 강
    a('<clipPath id="map"><rect x="40" y="108" width="920" height="492" rx="14"/></clipPath>')
    a(f'<g clip-path="url(#map)"><rect x="40" y="108" width="920" height="492" fill="{t["zone"]}"/>'
      f'<path d="{RIVER}" fill="none" stroke="{t["river"]}" stroke-width="40"/></g>')
    # 2학년 연장 구간: 속이 빈 선. 중간에 공사 중인 비공개 프로젝트역이 있다.
    ext = track([(870, 300), (922, 300), (922, 505)])
    a(f'<path d="{ext}" fill="none" stroke="{t["sub"]}" stroke-width="9"/><path d="{ext}" fill="none" stroke="{t["zone"]}" stroke-width="5"/>')
    a(f'<circle cx="922" cy="505" r="7" fill="{t["zone"]}" stroke="{t["sub"]}" stroke-width="2.5"/>')
    text(922, 534, "Year 2", 14, "sub", 600, "middle", True)
    a(f'<rect x="907" y="381" width="30" height="28" rx="14" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="4" stroke-dasharray="5 3"/>')
    a(f'<circle cx="922" cy="395" r="6" fill="{t["ink"]}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    a(f'<rect x="891" y="419" width="62" height="26" rx="6" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="2" stroke-dasharray="4 3"/>')
    text(922, 437, "SECRET", 13, "ink", 700, "middle")
    # 노선: 교차할 때 구분되도록 바탕색 테두리를 깐다
    for _, _, c, pts, _ in LINES.values():
        a(f'<path d="{track(pts)}" fill="none" stroke="{t["zone"]}" stroke-width="13"/>')
        a(f'<path d="{track(pts)}" fill="none" stroke="{c}" stroke-width="9"/>')
    for i, (_, _, c, pts, _) in enumerate(LINES.values()):
        a(f'<g><rect x="-16" y="-7.5" width="32" height="15" rx="6" fill="{c}" stroke="{t["bg"]}" stroke-width="2.5"/>'
          f'<path d="M-9.5,0H9.5" stroke="#FFF" stroke-width="4.5" stroke-dasharray="5 2"/>'
          f'<animateMotion dur="{22 + i * 3}s" repeatCount="indefinite" rotate="auto" calcMode="linear" keyTimes="0;.5;1" keyPoints="0;1;0" path="{track(pts)}"/></g>')
    for n, _, c, _, (x, y) in LINES.values():
        badge(x, y, n, c)
    for name, x, y, line in STATIONS:
        a(f'<circle cx="{x}" cy="{y}" r="8.5" fill="{t["bg"]}" stroke="{LINES[line][2]}" stroke-width="4"/>')
        text(x, y + 29, name, 15, w=600, anchor="middle", halo=True)

    def interchange(x, y, w):
        a(f'<rect x="{x - w / 2}" y="{y - 14}" width="{w}" height="28" rx="14" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="4"/>')
    for name, x, y, lx, ly, anchor, w in TRANSFERS:
        interchange(x, y, w)
        text(lx, ly, name, 16, w=700, anchor=anchor, halo=True)
    for name, note, x, y, lx, w, sw in PROJECTS:
        interchange(x, y, sw)
        a(f'<rect x="{x - sw / 2 + 8}" y="{y - 6}" width="{sw - 16}" height="12" rx="6" fill="{t["ink"]}"/>')
        a(f'<rect x="{lx - w / 2}" y="{y - 52}" width="{w}" height="28" rx="6" fill="{t["ink"]}"/>')
        text(lx, y - 32, name, 16, "bg", 700, "middle")
        text(lx, y - 60, note, 13, "sub", 600, "middle", True)
    # 범례
    a(f'<rect x="58" y="123" width="26" height="18" rx="9" fill="{t["bg"]}" stroke="{t["sub"]}" stroke-width="3"/>')
    text(92, 137, "Transfer", 13, "sub")
    a(f'<rect x="152" y="123" width="26" height="18" rx="9" fill="{t["bg"]}" stroke="{t["sub"]}" stroke-width="3"/>'
      f'<rect x="159" y="129" width="12" height="6" rx="3" fill="{t["sub"]}"/>')
    text(186, 137, "Project", 13, "sub")
    a(f'<path d="M272,132 H298" stroke="{t["sub"]}" stroke-width="8"/><path d="M272,132 H298" stroke="{t["zone"]}" stroke-width="4"/>')
    text(306, 137, "Planned", 13, "sub")
    # 전광판
    a(f'<rect x="40" y="618" width="920" height="187" rx="10" fill="#11161D" stroke="{t["edge"]}"/>')
    for x, h in ((66, "Station"), (190, "Tech Stack"), (500, "Announcement")):
        text(x, 645, h, 12, "#93A0AE")
    for i, (cur, tech, msg) in enumerate(BOARD):
        y = 676 + i * 35
        text(66, y, cur, 16, "#FFC857", 700); text(190, y, tech, 15, "#E6EBF0"); text(500, y, msg, 15, "#E6EBF0")
    a("</svg>")
    return "\n".join(o)


for k, t in THEMES.items():
    with open(f"metro-{k}.svg", "w", encoding="utf-8", newline="\n") as f:
        f.write(build(t))

# -*- coding: utf-8 -*-
"""把 Awesome-AI-Game 的 Markdown 编译成单文件静态站（GitHub Pages 可直接托管）。
用法：在仓库根目录执行 pip install markdown && python docs/build_site.py
设计：印刷档案风 · 纸张底色 + 书脊 + 衬线大字 + 网格细线 · 紫色主题
"""
import io, json, os, posixpath, re, html
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "index.html"

GROUPS = [
    ("start", "入门指南", [
        ("游戏开发全链路",   "humans/01_游戏开发全链路.md"),
        ("游戏类型总览",     "humans/02_游戏类型总览.md"),
        ("游戏术语词典",     "humans/03_游戏术语词典.md"),
        ("零基础 AI 做游戏路线图", "humans/04_零基础AI做游戏路线图.md"),
        ("游戏技术选型指南",  "humans/05_游戏技术选型指南.md"),
    ]),
    ("genres", "游戏类型百科", [
        ("类型速览", "humans/genres/README.md"),
    ] + [
        (name, f"humans/genres/{name}.md") for name in [
            "01_增量游戏","02_放置游戏","03_模拟经营","04_解压游戏","05_肉鸽游戏",
            "06_角色扮演","07_生存建造","08_平台跳跃","09_解谜游戏","10_塔防游戏",
            "11_卡牌构筑","12_沙盒游戏","13_视觉小说","14_节奏游戏","15_互动叙事",
            "16_物理模拟","17_动作游戏","18_街机躲避",
        ]
    ]),
    ("mechanics", "游戏机制百科", [
        ("机制速览", "humans/mechanics/README.md"),
    ] + [
        (name, f"humans/mechanics/{name}.md") for name in [
            "01_核心循环","02_正反馈","03_成长曲线","04_随机奖励","05_收集机制",
            "06_经济系统","07_解锁机制","08_游戏手感","09_游戏润色","10_新手引导",
            "11_随机事件","12_风险与收益","13_心流与难度","14_状态与存档",
        ]
    ]),
    ("resources", "资源导航", [
        ("开源项目",       "agents/02_开源项目.md"),
        ("资料库与数据源",  "agents/03_资料库与数据源.md"),
        ("AI 工具链",       "agents/04_AI工具链.md"),
        ("Skills 合集",     "agents/05_Skills合集.md"),
        ("官方文档与教程",  "agents/08_官方文档与教程.md"),
    ]),
    ("practice", "实战工具", [
        ("启动提示词",   "agents/00_启动提示词.md"),
        ("开发工作流",   "agents/01_开发工作流.md"),
        ("提示词库",     "agents/06_提示词库.md"),
        ("避坑指南",     "agents/07_避坑指南.md"),
    ]),
    ("cases", "案例拆解", [("网页小游戏与预算", "humans/06_热门AI小游戏拆解与预算.md"),
        ("商业游戏案例库", "humans/07_商业游戏案例库.md"),
        ("新手工期与成本", "humans/08_新手工期与成本.md"),
        ("个人开发者发行与变现", "humans/09_个人开发者发行与变现.md"),
        ("竖屏小游戏机制与复刻", "humans/10_竖屏小游戏机制与复刻.md"),
        ("游戏美术风格与视觉提示词", "humans/11_游戏美术风格与视觉提示词.md"),
        ("游戏声音与反馈", "humans/12_游戏声音与反馈.md"),
        ("试玩与验收", "humans/13_试玩与验收.md")]),
]

PAGES = []
for gk, gname, items in GROUPS:
    for title, rel in items:
        PAGES.append({"group": gk, "groupName": gname, "title": title, "path": rel})

slug_of = {}
for i, p in enumerate(PAGES):
    p["slug"] = f"page-{i}"
    slug_of[p["path"]] = p["slug"]

MD = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "md_in_html"])

def inline_svg(text, current_path):
    """把 ![图](x.svg) 替换成内联 SVG，单文件 HTML 不依赖外部路径。"""
    cur_dir = posixpath.dirname(current_path)
    def repl(m):
        alt, link = m.group(1), m.group(2).strip()
        if not link.lower().endswith(".svg"):
            return m.group(0)
        target = posixpath.normpath(posixpath.join(cur_dir, link))
        fp = ROOT / target
        if not fp.exists():
            print("MISSING SVG:", target); return m.group(0)
        svg = io.open(fp, encoding="utf-8").read()
        # 去掉 XML 声明，压缩成单行，适配内联
        svg = re.sub(r"<\?xml[^>]*\?>", "", svg).strip()
        return f'<figure class="concept-fig">{svg}<figcaption>{html.escape(alt)}</figcaption></figure>'
    return re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', repl, text)

def fix_links(text, current_path):
    cur_dir = posixpath.dirname(current_path)
    def repl(m):
        label, link = m.group(1), m.group(2).strip()
        if link.startswith(("http://","https://","mailto:","data:","#")):
            return m.group(0)
        target = link.split("#")[0]
        if not target.lower().endswith(".md"):
            return m.group(0)
        norm = posixpath.normpath(posixpath.join(cur_dir, target))
        if norm in slug_of:
            return f'[{label}](#{slug_of[norm]})'
        alt = posixpath.normpath(posixpath.join(norm, "README.md"))
        if alt in slug_of:
            return f'[{label}](#{slug_of[alt]})'
        return m.group(0)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', repl, text)

pages_html = []
search_data = []
for p in PAGES:
    fp = ROOT / p["path"]
    if not fp.exists():
        print("MISSING:", p["path"]); continue
    raw = io.open(fp, encoding="utf-8").read()
    converted = inline_svg(raw, p["path"])
    converted = fix_links(converted, p["path"])
    MD.reset()
    body = MD.convert(converted)
    plain = re.sub(r"<[^>]+>", " ", body)
    plain = html.unescape(re.sub(r"\s+", " ", plain)).strip()
    pages_html.append(
        f'<section class="page" id="{p["slug"]}" data-group="{p["group"]}">'
        f'<div class="crumb">{html.escape(p["groupName"])} <span>/</span> {html.escape(p["title"])}</div>'
        f'<article class="md">{body}</article>'
        f'</section>'
    )
    search_data.append({"slug": p["slug"], "title": p["title"], "text": plain[:4000]})

nav_html = []
for gk, gname, items in GROUPS:
    links = []
    for title, rel in items:
        links.append(f'<a href="#{slug_of[rel]}" data-slug="{slug_of[rel]}">{html.escape(title)}</a>')
    nav_html.append(
        f'<div class="nav-group" data-group="{gk}">'
        f'<div class="nav-title">{html.escape(gname)}</div>'
        f'{"".join(links)}</div>'
    )

import random
rng = random.Random(7)
art='<svg aria-hidden="true" class="art" viewBox="0 0 500 400"><circle cx="266" cy="197" r="179" fill="#ede6ff"/>'
for x,y,h in [(20,251,72),(172,205,76),(319,148,100)]:
 for a in range(0,128,8):
  for b in range(0,h,8):
   c=rng.choice(['#54359c','#49318a','#49277e']) if b>16 else rng.choice(['#9664ec','#b396ff']) if b else '#d3ff75'
   art+=f'<path fill="{c}" d="M{x+a} {y+b}h8v8h-8z"/>'
for x,y in [(121,164),(263,111),(319,86),(440,275),(54,104)]:
 art+=f'<path fill="#8253dd" d="M{x} {y}h5v7h7v5h-7v7h-5v-7h-7v-5h7z"/>'
art+='''<path d="M374 148V50" stroke="#302251" stroke-width="6"/><path fill="#8151dc" d="M377 50h62l-14 18 14 18h-62z"/>
<path fill="#301c5d" d="M190 161v-20h10v10h24v-10h10v20h7v30h-8v14h-12v-9h-18v9h-12v-14h-8v-30z"/><path stroke="white" stroke-width="5" d="M211 164v10m15-10v10"/><path stroke="#ff836b" stroke-width="7" d="M188 184h49m-48 0h-24v-8h-15"/></svg>'''
links=''.join(f'<a href="#page-{n}"><em>{l}</em>{t}<span>{u}</span><b>↗</b></a>' for n,l,t,u in [(49,'CASE','三款 Steam 游戏，AI 做了多少？','玩法、销量与开发经历'),(50,'PLAN','第一款游戏要做多久，花多少钱？','10 类游戏工期与成本算例'),(51,'SELL','没注册公司，游戏怎么赚钱？','六条发行路径与收款条件'),(1,'PLAY','找一个喜欢的玩法','浏览 18 种游戏类型'),(40,'TOOLS','挑工具和素材','模型、音效与字体')])
COVER = f"""
<section class="page cover" id="cover" data-group="start">
<div class="stage"><div><small>TOMOAI  /  新手指南</small><h1>从零开始，<br>做个小游戏。</h1><p>选一个玩法，让 AI 帮你写代码。<br>做出一个能发给朋友试玩的网页游戏。</p><a class="start" href="#page-3">零基础路线图　→</a>　 <a href="#page-0" style="color:inherit;font-size:14px">开发全流程</a></div>{art}</div><div class="list">{links}</div>
</section>
"""

CSS = """
:root{
  /* TOMOAI 专栏体配色（取自智井公众号排版工具 / app.js ARTICLE_STYLES.magazine） */
  --paper:#FBF9FF;--sheet:#FFFFFF;--sheet-2:#FBF9FF;
  --ink:#4f5870;--ink-2:#4f5870;--ink-3:#655e72;
  --head-1:#25163d;--head-2:#5b21a8;--accent:#8b5cf6;--accent-deep:#6d42bd;
  --rule:#eee7f8;--rule-2:#e6dcf5;
  --violet:#5b21a8;--violet-2:#7c3aed;--violet-3:#9b7dd4;--wash:#f5f0ff;--wash-soft:#fbf9ff;
  --hl:#e4d4ff;--code-bg:#241238;--mark:#e4d4ff;
  /* 字 */
  --sans:"PingFang SC","Microsoft YaHei","Noto Sans SC",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  --serif:"Songti SC","SimSun","Noto Serif CJK SC",Georgia,serif;
  --mono:ui-monospace,SFMono-Regular,Consolas,monospace;
  /* 间距 */
  --s1:6px;--s2:10px;--s3:16px;--s4:24px;--s5:32px;--s6:48px;--s7:72px;
  --ease:cubic-bezier(.22,1,.36,1);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:var(--sans);color:var(--ink);background:var(--paper);line-height:1.75;font-size:15px;-webkit-font-smoothing:antialiased}
a{color:var(--violet);text-decoration:none;transition:color .18s var(--ease)}
a:hover{color:var(--violet-2)}
:focus-visible{outline:2px solid var(--violet-2);outline-offset:2px}
/* 顶栏 */
.topbar{position:fixed;top:0;left:0;right:0;height:56px;background:var(--sheet);border-bottom:1px solid var(--rule);display:flex;align-items:center;gap:var(--s3);padding:0 var(--s4);z-index:50}
.topbar .logo{font-family:var(--serif);font-weight:700;font-size:18px;white-space:nowrap;color:var(--violet);display:flex;align-items:center;gap:var(--s2)}
.topbar .logo::before{content:"";width:12px;height:12px;background:var(--violet)}
.topbar .logo small{font-family:var(--sans);font-weight:400;color:var(--ink-3);font-size:13px;letter-spacing:0}
.search{margin-left:auto;position:relative}
.search input{width:240px;padding:7px 13px;border:1px solid var(--rule-2);border-radius:0;background:var(--sheet);font-size:14px;outline:none;font-family:inherit;color:var(--ink);transition:border-color .18s var(--ease)}
.search input::placeholder{color:var(--ink-3)}
.search input:focus{border-color:var(--violet);box-shadow:3px 3px 0 var(--wash)}
.results{position:absolute;right:0;top:38px;width:360px;max-height:60vh;overflow:auto;background:var(--sheet);border:1px solid var(--rule-2);box-shadow:4px 4px 0 var(--wash);display:none;z-index:99}
.results.show{display:block}
.results a{display:block;padding:var(--s3);border-bottom:1px solid var(--rule);color:var(--ink)}
.results a:hover{background:var(--sheet-2)}
.results .rt{font-weight:600;font-size:13px;color:var(--violet)}
.results .rx{font-size:12px;color:var(--ink-2);margin-top:3px}
.results em{background:var(--mark);font-style:normal}
.menu-btn{display:none;border:1px solid var(--rule-2);background:var(--sheet);padding:5px 10px;font-size:12px;cursor:pointer;color:var(--violet);font-family:inherit}
.progress{position:fixed;top:56px;left:0;height:2px;background:var(--violet);width:0;z-index:60}
/* 布局与目录 */
.layout{display:flex;padding-top:56px}
.sidebar{position:fixed;top:56px;bottom:0;width:238px;overflow-y:auto;background:var(--paper);border-right:1px solid var(--rule);padding:var(--s4) 0 60px}
.sidebar::-webkit-scrollbar{width:5px}.sidebar::-webkit-scrollbar-thumb{background:var(--rule-2)}
.sidebar.home-link a{display:block;margin:0 var(--s3) var(--s4);padding:8px 10px;font-weight:600;color:var(--violet);border:1px solid var(--rule-2);font-size:13px}
.sidebar.home-link a:hover{background:var(--wash);text-decoration:none}
.nav-group{margin-bottom:var(--s4)}
.nav-title{font-size:14px;font-weight:700;color:var(--head-2);padding:0 var(--s4);margin-bottom:var(--s1)}
.nav-group a{display:block;padding:6px var(--s4);color:var(--ink-2);font-size:14px;line-height:1.5;border-left:2px solid transparent;transition:background .18s var(--ease),color .18s var(--ease)}
.nav-group a:hover{background:var(--wash);color:var(--violet);text-decoration:none}
.nav-group a.active{border-left:3px solid var(--violet);background:var(--wash);color:var(--violet);font-weight:700;padding-left:calc(var(--s4) - 1px)}
/* 正文 */
.main{margin-left:238px;padding:var(--s5) 52px 100px;max-width:980px;width:100%}
.page{display:none}
.page:target,.page.active{display:block}
.crumb{font-size:13px;color:var(--ink-3);margin-bottom:var(--s5);padding-bottom:var(--s3);border-bottom:1px solid var(--rule)}
.crumb span{margin:0 var(--s2);color:var(--rule-2)}
/* 正文：精确对齐 TOMOAI 专栏体（magazine） */
article.md{color:var(--ink);font-size:16px;line-height:1.92;letter-spacing:.12px}
article.md h1{font-size:25px;line-height:1.42;color:var(--head-1);margin:var(--s4) 0 var(--s4);font-weight:760;letter-spacing:0}
article.md h2{font-size:20px;line-height:1.45;color:var(--head-2);margin:var(--s6) 0 var(--s4);font-weight:650;border-bottom:0}
article.md h3{font-size:16px;line-height:1.55;color:var(--head-2);margin:var(--s5) 0 var(--s3);font-weight:720;border-left:3px solid var(--accent);padding-left:var(--s3)}
article.md h4{font-size:17px;line-height:1.55;color:#2f2440;margin:var(--s4) 0 var(--s3);font-weight:760}
article.md p{margin:0 0 22px;color:var(--ink)}
article.md ul,article.md ol{padding-left:22px;margin:14px 0 16px}
article.md li{margin:6px 0;color:#424c5a}
article.md ul li::marker{color:var(--violet-3)}
article.md ol li::marker{color:var(--accent-deep);font-weight:760}
article.md strong{color:#2f2440;font-weight:760;background:var(--hl);padding:0 3px}
article.md em{color:var(--violet-2);font-style:italic}
article.md a{color:#465261;text-decoration:underline;text-decoration-color:var(--accent-deep)}
article.md code{background:var(--wash);border:1px solid var(--rule-2);border-radius:5px;color:var(--accent-deep);padding:2px 6px;font-size:.9em;font-family:var(--mono)}
article.md pre{background:var(--code-bg);border:1px solid var(--violet-2);border-radius:10px;color:#f4ebff;padding:0;overflow:hidden;font-size:14px;line-height:1.8;margin:26px 0}
article.md pre code{display:block;background:none;border:0;color:inherit;padding:18px 20px;overflow-x:auto;white-space:pre}
article.md table{border-collapse:collapse;width:100%;margin:var(--s4) 0;font-size:14px;display:block;overflow-x:auto;border:1px solid var(--rule-2);border-radius:10px}
article.md th,article.md td{border:0;border-bottom:1px solid var(--rule);padding:11px 13px;text-align:left;vertical-align:top}
article.md th{background:var(--wash);border-bottom:2px solid var(--rule-2);font-family:var(--sans);font-size:14px;letter-spacing:0;text-transform:none;color:var(--head-2);font-weight:760}
article.md tbody tr:hover{background:var(--wash-soft)}
article.md blockquote{margin:28px 0;padding:19px 21px;border:1px solid var(--rule-2);background:var(--wash-soft);border-radius:12px;line-height:1.9;font-size:16px;color:#574f63}
article.md hr{border:0;border-top:1px solid var(--rule);margin:36px 0}
/* 概念图 */
article.md .concept-fig{margin:var(--s5) 0;background:var(--sheet);border:1px solid var(--rule-2);padding:var(--s3) var(--s3) 0}
article.md .concept-fig svg{display:block;width:100%;height:auto}
article.md .concept-fig figcaption{font-size:13px;color:var(--ink-3);padding:var(--s2) var(--s1);border-top:1px solid var(--rule);text-align:center}
/* 折叠区：给 AI 看的 */
article.md details{margin:var(--s5) 0 0;border:1px solid var(--rule-2);background:var(--sheet-2)}
article.md details summary{cursor:pointer;padding:var(--s3) var(--s4);font-size:14px;font-weight:600;color:var(--violet);list-style:none;user-select:none}
article.md details summary::-webkit-details-marker{display:none}
article.md details summary::before{content:"＋ ";font-weight:700}
article.md details[open] summary::before{content:"－ "}
article.md details summary:hover{background:var(--wash)}
article.md details>*{margin-left:var(--s4);margin-right:var(--s4)}
article.md details p:last-child{margin-bottom:var(--s4)}
.pager{display:flex;justify-content:space-between;gap:var(--s4);margin-top:var(--s7);padding-top:var(--s4);border-top:1px solid var(--rule);font-size:14px}
.pager a{flex:1}.pager .next{text-align:right}
.footer{margin-top:var(--s6);padding-top:var(--s3);border-top:1px solid var(--rule);font-size:13px;color:var(--ink-3)}
/* 封面 */
.cover{display:none}.cover.active{display:block}
.cover-inner{max-width:820px;margin:0 auto}
.cover-sheet{position:relative;background:var(--sheet);border:1px solid var(--rule-2);padding:var(--s6) var(--s6) var(--s5) calc(var(--s6) + 10px);overflow:hidden}
.cover-sheet::before{content:"";position:absolute;left:0;top:0;bottom:0;width:10px;background:var(--violet)}
.cover-sheet::after{content:"";position:absolute;inset:0;pointer-events:none;background-image:linear-gradient(to right,rgba(91,33,168,.045) 1px,transparent 1px),linear-gradient(to bottom,rgba(91,33,168,.045) 1px,transparent 1px);background-size:28px 28px}
.cover-sheet>*{position:relative;z-index:1}
.cover-title-block{position:relative;margin-top:var(--s5)}
.cover-title{font-family:var(--serif);font-size:clamp(52px,8vw,88px);line-height:1.04;letter-spacing:-.05em;color:var(--head-1);font-weight:700;margin:0}
.cover-title span{display:block}
.cover-title .indent{padding-left:1.1em}
.cover-sub{font-size:16px;color:var(--ink-2);margin:var(--s4) 0 0}
.cover-main{max-width:56ch;margin-top:var(--s6)}
.cover-lead{font-family:var(--serif);font-size:23px;line-height:1.6;color:var(--ink);margin:0 0 var(--s3)}
.cover-desc{font-size:16px;line-height:1.95;color:var(--ink-2);margin:0}
.cover-bottom{display:flex;align-items:flex-end;gap:var(--s6);margin-top:var(--s6);padding-top:var(--s4);border-top:1px solid var(--rule)}
.cover-stat b{font-family:var(--serif);font-size:34px;line-height:1;color:var(--violet);display:block}
.cover-stat span{font-size:13px;color:var(--ink-3)}
.cover-stamp{margin-left:auto;font-size:13px;line-height:1.7;color:var(--violet);border:1px solid var(--violet-3);padding:var(--s2) var(--s3);text-align:center;transform:rotate(-2deg)}
.start-block{margin-top:var(--s6)}
.start-title{font-family:var(--serif);font-size:24px;color:var(--head-1);margin:0 0 var(--s4)}
.start-grid{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--rule-2);border:1px solid var(--rule-2)}
.start-grid a{display:block;padding:var(--s4);background:var(--sheet);color:var(--ink);transition:background .18s var(--ease)}
.start-grid a:hover{background:var(--wash);text-decoration:none}
.start-grid b{display:block;font-family:var(--serif);font-size:17px;color:var(--violet);margin-bottom:var(--s2)}
.start-grid .desc{font-size:14px;color:var(--ink-2)}
.cover-actions{margin-top:var(--s4)}
.btn-primary{display:inline-flex;align-items:center;min-height:46px;padding:0 var(--s5);background:var(--violet);color:#fff;font-size:15px;font-weight:600;border:0}
.btn-primary:hover{background:var(--head-1);color:#fff}
.tip{margin-top:var(--s4);font-size:13px;color:var(--ink-2);border-left:2px solid var(--violet-3);padding-left:var(--s3)}
@media(max-width:820px){
 .sidebar{transform:translateX(-100%);transition:transform .2s var(--ease);box-shadow:4px 0 20px rgba(28,25,35,.12)}
 .sidebar.open{transform:translateX(0)}
 .main{margin-left:0;padding:var(--s4) var(--s4) 80px}
 .menu-btn{display:inline-block}
 .search input{width:130px}
 .results{width:min(340px,90vw)}
 .cover-sheet{padding:var(--s5) var(--s4) var(--s4) calc(var(--s4) + 10px)}
 .cover-title{font-size:40px}
 .cover-bottom{gap:var(--s4);flex-wrap:wrap}
 .cover-stamp{margin-left:0}
 .start-grid{grid-template-columns:1fr}
}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important;transition:none!important;animation:none!important}}
"""

JS = """
const pages = %s;
const navLinks = [...document.querySelectorAll('.nav-group a')];
const sections = [...document.querySelectorAll('.page')];
function curSlug(){ const h=location.hash.slice(1)||'cover'; return sections.some(s=>s.id===h)?h:'cover'; }
function show(){
  const s=curSlug();
  sections.forEach(x=>x.classList.toggle('active',x.id===s));
  navLinks.forEach(a=>a.classList.toggle('active',a.dataset.slug===s));
  const idx=pages.findIndex(p=>p.slug===s);
  const pager=document.getElementById('pager');
  if(pager){
    const prev=idx>0?pages[idx-1]:null, next=idx<pages.length-1?pages[idx+1]:null;
    pager.innerHTML=(prev?'<a class="prev" href="#'+prev.slug+'">← '+prev.title+'</a>':'<span></span>')
      +(next?'<a class="next" href="#'+next.slug+'">'+next.title+' →</a>':'<span></span>');
  }
  window.scrollTo({top:0,behavior:'instant'});
  document.querySelector('.sidebar')?.classList.remove('open');
}
window.addEventListener('hashchange',show);
show();
window.addEventListener('scroll',()=>{
  const h=document.documentElement.scrollHeight-innerHeight;
  document.getElementById('progress').style.width=(h>0?scrollY/h*100:0)+'%%';
});
document.getElementById('menuBtn').onclick=()=>document.querySelector('.sidebar').classList.toggle('open');

const input=document.getElementById('q'), box=document.getElementById('results');
function esc(s){return s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));}
function mark(text,q){
  if(!q) return esc(text.slice(0,150));
  const i=text.toLowerCase().indexOf(q.toLowerCase());
  if(i<0) return esc(text.slice(0,150));
  const a=Math.max(0,i-40), b=Math.min(text.length,i+q.length+80);
  return esc(text.slice(a,i))+'<em>'+esc(text.slice(i,i+q.length))+'</em>'+esc(text.slice(i+q.length,b));
}
input.addEventListener('input',()=>{
  const q=input.value.trim();
  if(!q){box.classList.remove('show');box.innerHTML='';return;}
  const hits=pages.filter(p=>(p.title+p.text).toLowerCase().includes(q.toLowerCase())).slice(0,12);
  box.innerHTML=hits.length?hits.map(p=>'<a href="#'+p.slug+'"><div class="rt">'+esc(p.title)+'</div><div class="rx">'+mark(p.text,q)+'</div></a>').join(''):'<a><div class="rx">没有找到匹配内容</div></a>';
  box.classList.add('show');
});
document.addEventListener('click',e=>{if(!e.target.closest('.search'))box.classList.remove('show');});
""" % json.dumps(search_data, ensure_ascii=False)

CSS += '\n/* 阅读体验 */\nbody{background:#f8f7fb;color:#3f3b4b}\n.topbar{height:64px;padding:0 32px;background:rgba(255,255,255,.96);backdrop-filter:blur(14px)}\n.topbar .logo::before{width:10px;height:10px;border-radius:3px;transform:rotate(45deg)}\n.search input{border-radius:9px;background:#f8f6fc;padding:9px 14px}\n.layout{padding-top:64px}.progress{top:64px}.sidebar{top:64px;background:#fbfaff;padding-top:30px}\n.nav-title{font-size:12px;letter-spacing:.06em;color:#81748e}.nav-group a{margin:2px 12px;padding:8px 12px;border-radius:7px;border-left:0}\n.nav-group a.active{border-left:0;padding-left:12px;background:#eee8fa}\n.main{max-width:1120px;padding:48px 64px 100px}\n.cover-inner{max-width:900px}.cover-sheet{border:0;border-radius:20px;padding:64px;background:linear-gradient(135deg,#faf7ff 0%,#f0e8fc 100%);box-shadow:0 18px 55px rgba(61,36,92,.07)}\n.cover-sheet::before{display:none}.cover-sheet::after{background-image:radial-gradient(circle at 88% 18%,rgba(145,103,213,.18),transparent 31%)}\n.cover-title-block{margin-top:0}.cover-title{font-family:var(--sans);font-size:clamp(48px,7vw,76px);line-height:1.12;letter-spacing:-.045em}.cover-title .indent{padding-left:0;color:#7041ae}\n.cover-sub{font-size:14px;letter-spacing:.12em;color:#776787}.cover-main{margin-top:40px}.cover-lead{font-family:var(--sans);font-weight:650;font-size:21px;color:#30243d}.cover-desc{max-width:52em;color:#62596d}\n.cover-bottom{margin-top:40px}.cover-stamp{border:0;transform:none;text-align:right;color:#756485}\n.start-block{margin-top:56px}.start-title{color:#30243d}.start-grid a{border-radius:12px;background:#fff;box-shadow:0 6px 24px rgba(58,37,85,.04);transition:transform .2s,box-shadow .2s}.start-grid a:hover{transform:translateY(-3px);box-shadow:0 12px 30px rgba(58,37,85,.1)}\narticle.md{max-width:760px;color:#45404e}article.md h1{font-size:32px;letter-spacing:-.02em}article.md h2{color:#38284a}article.md strong{background:#f1eafa}article.md blockquote{border-left:3px solid #a886d6}\n@media(max-width:768px){.topbar{height:56px;padding:0 16px}.layout{padding-top:56px}.progress{top:56px}.sidebar{top:56px}.main{padding:24px 20px 72px}.cover-sheet{padding:36px 26px;border-radius:14px}.cover-title{font-size:46px}.cover-main{margin-top:30px}.cover-bottom{gap:24px}.cover-stamp{text-align:left}article.md h1{font-size:27px}}\n@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}\n'

CSS += '\n/* Unslop-inspired reading polish — Damir Sokolovsky, CC BY 4.0 */\n:root{--paper:#f8f8f9;--sheet:#fff;--sheet-2:#fafafa;--ink:#393740;--ink-2:#57535f;--ink-3:#736f7a;--head-1:#24212b;--head-2:#392b4c;--rule:#eae9ed;--rule-2:#dedce3;--wash:#f3eff8;--wash-soft:#faf9fb;--hl:#f0ebf6}\nbody{background:var(--paper)}\n.topbar{background:#fff;backdrop-filter:none}.topbar .logo{font-family:var(--sans);font-size:16px;color:#342943}.topbar .logo::before{transform:none;border-radius:0;width:4px;height:20px;background:#704a9b}\n.sidebar{background:#fff}.sidebar .home-link a{display:block;margin:0 12px 24px;padding:10px 12px;color:#633b91;font-weight:600;border-bottom:1px solid var(--rule)}\n.nav-title{font-weight:600;letter-spacing:0}.nav-group a{font-size:13px}.nav-group a.active{background:#f1edf6}\n.main{padding-top:48px}.cover-sheet{background:#fff;border:1px solid var(--rule);box-shadow:none;border-radius:4px;padding:56px 60px}\n.cover-sheet::after{display:none}.cover-title{font-size:clamp(44px,6vw,68px);font-weight:600;line-height:1.2;letter-spacing:0}.cover-title .indent{color:#68418c}.cover-sub{letter-spacing:0;color:#716c78}\n.cover-main{margin-top:40px}.cover-lead{font-weight:600;font-size:20px}.cover-desc{line-height:1.9}.cover-bottom{border-top:1px solid var(--rule);align-items:center}.cover-stat b{font-family:var(--sans);font-size:26px;font-weight:500}.cover-stamp{font-size:12px}\n.btn-primary{border-radius:4px}.start-block{margin-top:48px}.start-title{font-size:21px;font-weight:600}.start-grid{gap:0}.start-grid a{border-radius:0;box-shadow:none;border:0;border-top:1px solid var(--rule-2);background:transparent;padding:20px 12px}.start-grid a:hover{transform:none;box-shadow:none;background:#f1eef5}.start-grid a b{font-weight:600}.tip{color:var(--ink-3)}\narticle.md{line-height:1.95;letter-spacing:0}article.md h1{font-weight:600}article.md h2{font-weight:600}article.md h3{font-weight:600}article.md strong{font-weight:600}article.md em{font-style:normal}article.md blockquote{background:#faf9fb;border-radius:4px}article.md table{border-radius:4px}article.md pre{border-radius:4px;border:0}\n@media(max-width:768px){.cover-sheet{padding:36px 24px}.cover-title{font-size:42px}.main{padding:24px 20px 72px}.start-grid a{padding:16px 8px}}\n'

CSS += '\n/* Editorial reading system */\n:root{--paper:#faf8fd;--sheet:#fff;--sheet-2:#faf8fd;--ink:#4d4757;--ink-2:#625b6d;--ink-3:#71697b;--head-1:#251831;--head-2:#4c2b68;--violet:#623494;--violet-2:#7542a8;--rule:#ebe5ef;--rule-2:#e0d6e8;--wash:#f3edf8;--wash-soft:#fcfafd}\nbody{background:var(--paper)}\n.topbar{background:#fff;border-bottom:1px solid var(--rule);height:64px}.topbar .logo{font-family:var(--serif);font-size:17px;color:#43245c}.topbar .logo::before{width:9px;height:9px;background:#76509b;transform:none;border-radius:0}\n.sidebar{background:#faf8fd;border-right:1px solid var(--rule);top:64px}.sidebar .home-link a{border:0;margin:0 12px 22px;padding:10px 12px;background:#f0e8f6;color:#5a3082}.nav-title{color:#756781;font-size:12px}.nav-group a{font-size:13px;color:#5c5464}.nav-group a.active{background:#eee5f5;color:#5f3289}\n.main{max-width:1160px;padding:48px 64px 100px}.cover-inner{max-width:920px}.cover-sheet{display:grid;grid-template-columns:minmax(0,1fr) minmax(230px,.77fr);column-gap:56px;align-items:end;background:#fff;border:1px solid #eee8f1;border-radius:0;box-shadow:none;padding:64px;overflow:visible}.cover-sheet::before,.cover-sheet::after{display:none}\n.cover-title-block{margin:0;align-self:start}.cover-title{font-family:var(--serif);font-size:clamp(50px,5.8vw,76px);font-weight:700;line-height:1.13;letter-spacing:0;color:#2d193c}.cover-title .indent{padding-left:0;color:#683b8f}.cover-sub{margin-top:22px;font-size:14px;letter-spacing:0;color:#776d7c;line-height:1.8}\n.cover-main{margin:0;max-width:none;border-left:1px solid #e9e0ee;padding-left:32px}.cover-lead{font-family:var(--serif);font-size:21px;line-height:1.65;font-weight:600;color:#3a2948;margin-bottom:18px}.cover-desc{font-size:14px;line-height:2;color:#655d6b}.cover-actions{margin-top:24px}.btn-primary{min-height:44px;padding:0 20px;border-radius:0;font-size:14px;background:#65358e}.btn-primary:hover{background:#452061}\n.cover-bottom{grid-column:1/-1;margin-top:64px;padding-top:22px;border-top:1px solid var(--rule);align-items:center;gap:36px}.cover-stat{display:flex;align-items:baseline;gap:8px}.cover-stat b{font-family:var(--serif);font-size:26px;color:#63388a}.cover-stat span{font-size:12px}.cover-stamp{padding:0;color:#817588;text-align:right;line-height:1.6}\n.start-block{margin-top:48px}.start-title{font-family:var(--serif);font-size:25px;color:#2d193c;margin:0 0 22px}.start-grid{display:grid;grid-template-columns:1fr 1fr;gap:0 32px;background:none;border:0}.start-grid a{padding:19px 0;border:0;border-top:1px solid #e4dbe9;background:transparent;box-shadow:none;border-radius:0}.start-grid a:hover{background:transparent;transform:none;box-shadow:none}.start-grid b{font-family:var(--sans);font-size:15px;font-weight:600;color:#4d315f;margin-bottom:5px}.start-grid .desc{font-size:13px;color:#77707a}.start-grid a:hover b{color:#8a55aa}.tip{background:none;border-left:2px solid #bda5cd;padding-left:16px;color:#776e7b;font-size:13px}\narticle.md{max-width:760px;font-size:16px;line-height:1.95;color:#47414e}article.md h1{font-family:var(--serif);font-size:32px;line-height:1.45;color:#2e1b3a}article.md h2{color:#4f2e68}article.md h3{border-left-color:#9c76b9}article.md a{color:#623b80}article.md strong{background:#f1eaf5}article.md blockquote{background:#f8f4fa;border-left:3px solid #aa8abe}\n@media(max-width:820px){.topbar{height:56px}.sidebar{top:56px}.main{padding:24px 20px 72px}.cover-sheet{display:block;padding:36px 26px}.cover-title{font-size:46px}.cover-main{border-left:0;border-top:1px solid var(--rule);padding:24px 0 0;margin-top:28px}.cover-bottom{margin-top:32px;gap:24px}.cover-stamp{margin-left:auto;text-align:right}.start-grid{grid-template-columns:1fr}.start-grid a{padding:16px 0}article.md h1{font-size:27px}}\n'

CSS += '\n/* Editorial issue and learning path */\n:root{--paper:#f9f8f5;--sheet:#fff;--ink:#3f3940;--ink-2:#625b62;--ink-3:#746b73;--head-1:#28212b;--head-2:#4d305b;--rule:#e8e2e5;--rule-2:#ddd5dd;--wash:#f1ebf3}\nbody{background:var(--paper)}.topbar{background:#f9f8f5;border-bottom:1px solid #ddd6db}.topbar .logo{font-family:var(--sans);font-weight:600;color:#28212b}.topbar .logo::before{display:none}.search input{background:#fff;border-color:#ded7df}.sidebar{background:#f9f8f5;border-right:1px solid #e6e0e3}.main{max-width:1400px;padding:40px 64px 96px}\n.edition{max-width:1060px;margin:auto}.edition-meta{display:flex;justify-content:space-between;gap:24px;padding:0 0 18px;border-bottom:1px solid #dcd5da;font-size:12px;color:#776d78}.edition-feature{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(230px,.7fr);gap:64px;padding:54px 0 60px;border-bottom:1px solid #dcd5da}.edition-kicker{color:#795388;font-size:13px}.edition-intro h1{font-family:var(--serif);font-size:clamp(48px,6vw,76px);font-weight:600;line-height:1.2;letter-spacing:0;color:#29212c;margin:22px 0 28px}.edition-intro p{max-width:500px;color:#625b62;line-height:2;font-size:15px}.edition-action{display:inline-block;margin-top:18px;color:#623879;border-bottom:2px solid #79528f;padding-bottom:8px;font-size:14px}.edition-action span{margin-left:8px}.edition-aside{border-left:1px solid #ddd5db;padding-left:32px}.edition-aside h2,.journey-heading h2{font-family:var(--serif);color:#2a222d;font-size:23px;margin:0 0 16px}.edition-aside a{display:block;padding:14px 0;border-bottom:1px solid #e1dbe0}.edition-aside small{display:block;color:#8b7092;font-size:12px}.edition-aside b{display:flex;justify-content:space-between;margin-top:5px;font-weight:600;font-size:14px;color:#3d3340}.edition-aside a:hover b{color:#805498}.edition-aside b span{font-weight:400}\n.journey{padding:60px 0 20px}.journey-heading{display:flex;justify-content:space-between;gap:40px;align-items:end}.journey-heading h2{font-size:30px;line-height:1.5;margin:14px 0 0}.journey-heading>p{max-width:270px;color:#776f75;font-size:14px;line-height:1.9;margin:0}.journey-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:32px;border-top:2px solid #755083}.journey-steps a{display:flex;flex-direction:column;align-items:start;padding:22px 0;color:inherit}.journey-steps a>span{font-family:Georgia,serif;color:#9479a0;font-size:28px}.journey-steps h3{font-size:16px;color:#302a31;margin:20px 0 8px}.journey-steps p{font-size:13px;line-height:1.9;color:#706970;margin:0 0 20px}.journey-steps b{margin-top:auto;font-size:13px;font-weight:400;color:#704886;border-bottom:1px solid #b8a1c0;padding-bottom:4px}.journey-steps a:hover b{color:#4d205f}.edition-end{display:flex;justify-content:space-between;gap:20px;border-top:1px solid #dcd5da;padding-top:20px;margin-top:24px;font-size:12px;color:#81777f}\narticle.md{color:#403a40;max-width:760px}article.md h1{font-family:var(--serif);color:#2d2530}article.md h2{color:#4f345a}article.md h3{color:#4f345a}article.md strong{background:#f0eaf1}article.md blockquote{background:#f5f1f4}.footer{color:#81777f}\n@media(max-width:820px){.main{padding:24px 20px 72px}.edition-feature{grid-template-columns:1fr;gap:32px;padding:36px 0}.edition-intro h1{font-size:46px}.edition-aside{border-left:0;border-top:1px solid #ddd5db;padding:24px 0 0}.journey{padding-top:44px}.journey-heading{display:block}.journey-heading>p{margin-top:14px}.journey-steps{grid-template-columns:repeat(2,1fr);gap:0 24px}.journey-steps a{border-bottom:1px solid #e1dbe0}.edition-meta,.edition-end{font-size:11px}}\n@media(max-width:420px){.topbar .logo small{display:none}.journey-steps{grid-template-columns:1fr}.edition-meta span:last-child{display:none}}\n'

CSS += '\n/* 关注方式 */\n.follow{display:flex;justify-content:space-between;gap:32px;align-items:flex-start;padding:28px 0 32px}.follow-intro h2{font-family:var(--serif);font-size:20px;font-weight:600;color:var(--head-1);margin:0 0 8px}.follow-intro p{font-size:13px;color:var(--ink-3);margin:0}.follow-codes{display:flex;gap:20px}.follow-codes figure{width:168px;margin:0;text-align:center}.follow-codes img{display:block;width:100%;height:auto;background:white}.follow-codes figcaption{margin-top:8px;font-size:13px;color:var(--ink-2)}.footer-credits{border-top:1px solid var(--rule);padding-top:16px;line-height:1.8}@media(max-width:600px){.follow{flex-direction:column;gap:20px}.follow-codes{width:100%;gap:16px}.follow-codes figure{width:min(168px,calc((100% - 16px)/2))}}\n'

CSS += '\n.follow-github{display:inline-block;margin-top:16px;padding-bottom:4px;border-bottom:1px solid #ae98ba;color:#67417a;font-size:13px}.follow-github:hover{color:#422251}\n'

CSS += '\n.follow-codes figure a{display:flex;align-items:center;justify-content:center;width:100%;aspect-ratio:3/4;background:#fff}.follow-codes img{width:100%;height:100%;object-fit:contain}\n'

CSS += """
body:has(#cover.active),body:has(#cover.active) .topbar{background:#fcfbff!important}
.logo:before{content:"✜";color:#7646cf;margin-right:10px}
body:has(#cover.active) .sidebar:not(.open){display:none}
body:has(#cover.active) .main{margin:auto!important;padding:0 5vw!important;max-width:1260px!important}
#cover{padding:0!important;max-width:none!important;background:transparent!important;border:none!important}
#cover .stage{display:flex;align-items:center;position:relative;min-height:455px;justify-content:space-between;margin-top:30px}
#cover .stage h1{font:850 clamp(40px,5vw,74px)/1.17 "Microsoft YaHei";letter-spacing:-.055em;margin:20px 0;color:inherit;border:0;padding:0}
#cover .stage p{font:16px/1.9 "Microsoft YaHei";color:inherit;margin:0 0 30px;opacity:.83}
#cover .stage small{font: bold 13px monospace;letter-spacing:2px;color:inherit}
#cover .start{display:inline-block;background:#6334bd;color:white;padding:11px 22px;border-radius:7px;font-weight:bold}
#cover a:hover{opacity:.7;text-decoration:none}
#cover .art{width:49%;flex:none}
#cover .list a{display:flex;align-items:center;gap:3vw;padding:19px 0;border-top:1px solid #bab3cc;color:#221931;font-size:19px;font-weight:bold}
#cover .list span{font:14px "Microsoft YaHei";color:#706480}
#cover .list b{margin-left:auto;color:#6537b7}
#cover .list em{font:14px monospace;color:#7346bc}
#cover .list{margin:34px 0 70px}
@media(max-width:760px){#cover .stage{flex-direction:column!important;align-items:start;padding:12px 0!important}#cover .art{width:min(90%,340px);align-self:center;margin-top:20px}#cover .list span{display:none}#cover .list a{font-size:15px}}
"""
HTML = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI 游戏白皮书 · 零基础 AI 游戏开发知识库</title>
<meta name="description" content="AI 游戏白皮书：一份给零基础用户和 AI Agent 的游戏开发指南。游戏基础认知、类型机制百科、开发资源与避坑指南。">
<meta name="theme-color" content="#4C1D95">
<style>__CSS__</style></head><body>
<header class="topbar">
  <button class="menu-btn" id="menuBtn">目录</button>
  <div class="logo">AI 游戏白皮书 <small>TOMOAI · 智井AI</small></div>
  <div class="search"><input id="q" placeholder="搜索全书…" autocomplete="off"><div class="results" id="results"></div></div>
</header>
<div class="progress" id="progress"></div>
<div class="layout">
  <nav class="sidebar">
    <div class="home-link"><a href="#cover">封面 / 从这里开始</a></div>
    __NAV__
  </nav>
  <main class="main">
    __COVER__
    __PAGES__
    <div class="pager" id="pager"></div>
    <footer class="footer"><div class="follow"><div class="follow-intro"><h2>关注智井AI</h2><p>关注智井AI，了解更多 AI 工具测评与实战方法。</p><a class="follow-github" href="https://github.com/NEKOINEKOI" target="_blank" rel="noopener noreferrer">浏览我的 GitHub 主页 <span aria-hidden="true">↗</span></a></div><div class="follow-codes"><figure><a href="assets/wechat-public-account.png" target="_blank" rel="noopener" aria-label="打开公众号二维码原图"><img src="assets/wechat-public-account.png" alt="智井AI 公众号二维码" loading="lazy"></a><figcaption>公众号 · 智井AI</figcaption></figure><figure><a href="assets/video-channel.png" target="_blank" rel="noopener" aria-label="打开视频号二维码原图"><img src="assets/video-channel.png" alt="智井AI 视频号二维码" loading="lazy"></a><figcaption>视频号 · 智井AI</figcaption></figure></div></div><div class="footer-credits">AI 游戏白皮书 · 由 TOMOAI · 智井AI 整理维护 · 免费开放，仅供学习交流，禁止商用 · 第三方资源遵循各自原始授权</div></footer>
  </main>
</div>
<script>__JS__</script></body></html>"""

HTML = (HTML.replace("__CSS__", CSS).replace("__NAV__", "".join(nav_html))
        .replace("__COVER__", COVER).replace("__PAGES__", "\n".join(pages_html))
        .replace("__JS__", JS))

OUT.parent.mkdir(parents=True, exist_ok=True)
io.open(OUT, "w", encoding="utf-8").write(HTML)
print("written:", OUT, "size:", len(HTML), "bytes, pages:", len(PAGES))
print("search pages:", len(search_data))

# Uso: python3 -I build_deck.py
#  → presentacion.html  (para proyectar: flechas, N = notas, láminas de captura editables)
#  → "Propiman - Para administradoras vX.pdf" en la carpeta superior (sin láminas de captura)
import pathlib, subprocess, json

VER = "v0.3"
sp = pathlib.Path(__file__).parent.parent   # raíz del repo (fonts/, img/)
import os
DRIVE = pathlib.Path(os.environ.get("PMV_SALIDA", str(sp/"_salida")))   # carpeta del PDF (la de Drive, por variable de entorno)
DRIVE.mkdir(exist_ok=True)
PDF = DRIVE / f"Propiman - Para administradoras {VER}.pdf"

NAVY = "#0D132D"; CORAL = "#FF5B6E"; DEEP = "#C62F45"; MUTED = "#586079"; LINE = "#E1E4EE"

def ico(name, c=DEEP, s=24, w=2):
    p = {
     "bill": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6M9 16h3"/>',
     "bank": '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18"/>',
     "chart": '<path d="M4 20V10M10 20V4M16 20v-7M3 20h18"/>',
     "spark": '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
     "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8"/>',
     "mega": '<path d="M3 10v4l11 5V5zM14 8h3a3 3 0 0 1 0 6h-3M6 14l1 6h3l-1-5"/>',
     "inbox": '<path d="M4 4h16v16H4z"/><path d="M4 14h5l1 2h4l1-2h5"/>',
     "shield": '<path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
     "wrench": '<path d="M14 6a4 4 0 0 0 5 5l-9 9-3-3 9-9a4 4 0 0 1-2-2z"/>',
     "vote": '<rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10l3-6 5 2-2 4M8 15h8"/>',
     "build": '<path d="M4 21V5l8-3v19M12 8h8v13M7 8h2M7 12h2M7 16h2M15 12h2M15 16h2M2 21h20"/>',
     "excel": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>',
     "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
     "phone": '<path d="M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
     "paper": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
     "folder": '<path d="M3 6h6l2 2h10v11H3z"/>',
     "list": '<path d="M9 6h11M9 12h11M9 18h11M4 6h1M4 12h1M4 18h1"/>',
     "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h1M12 12h1M16 12h0M8 16h1M12 16h1M16 16v0"/>',
     "book": '<path d="M4 4h7a3 3 0 0 1 3 3v14a3 3 0 0 0-3-3H4zM20 4h-6"/><path d="M20 4v14h-6"/>',
     "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
     "team": '<circle cx="9" cy="8" r="3.5"/><circle cx="17" cy="9" r="2.5"/><path d="M2 20a7 7 0 0 1 14 0M15 14a5 5 0 0 1 7 5"/>',
     "check": '<path d="M5 12l4 4 10-10"/>',
     "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
     "hand": '<path d="M7 11V6a2 2 0 0 1 4 0v5M11 10V4a2 2 0 0 1 4 0v6M15 10V6a2 2 0 0 1 4 0v8a7 7 0 0 1-7 7h-1a7 7 0 0 1-6-3l-2-4a2 2 0 0 1 3-2l2 2"/>',
     "route": '<circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="5" r="2.5"/><path d="M8.5 19H16a3 3 0 0 0 0-6H8a3 3 0 0 1 0-6h7.5"/>',
     "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8l6 4-6 4z"/>',
     "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
     "refresh": '<path d="M20 11a8 8 0 0 0-14-5L4 8M4 4v4h4M4 13a8 8 0 0 0 14 5l2-2M20 20v-4h-4"/>',
     "rocket": '<path d="M5 15c-1 2-1 4-1 5 1 0 3 0 5-1M9 15l-3-3c2-5 6-9 14-9 0 8-4 12-9 14z"/><circle cx="15" cy="9" r="1.8"/>',
     "card": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',
     "heart": '<path d="M12 20s-8-5-8-11a4 4 0 0 1 8-1 4 4 0 0 1 8 1c0 6-8 11-8 11z"/>',
    }[name]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

# ---------------------------------------------------------------- CSS
CSS = '''
@font-face{font-family:'Manrope';font-weight:500;src:url(fonts/manrope-500.ttf) format('truetype')}
@font-face{font-family:'Manrope';font-weight:600;src:url(fonts/manrope-600.ttf) format('truetype')}
@font-face{font-family:'Manrope';font-weight:700;src:url(fonts/manrope-700.ttf) format('truetype')}
@font-face{font-family:'Manrope';font-weight:800;src:url(fonts/manrope-800.ttf) format('truetype')}
@font-face{font-family:'Playfair';font-weight:600;font-style:italic;src:url(fonts/playfair-italic-600.ttf) format('truetype')}
:root{--midnight:#0D132D;--ink:#0B1026;--muted:#586079;--bg:#F5F6FA;--surface:#FFFFFF;--line:#E1E4EE;
--coral:#FF5B6E;--coral-text:#E6435A;--coral-deep:#C62F45;--coral-soft:#FFE9EC;--coral-on-dark:#FF7A8A;
--panel-dark:#121935;--line-dark:#252E52;--ink-on-dark:#EEF1F8;--muted-on-dark:#A3AAC2}
@page{size:1280px 720px;margin:0}
*{box-sizing:border-box;margin:0;padding:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Manrope',Arial,sans-serif;font-weight:500;color:var(--ink);font-size:18px;line-height:26px}
.slide{width:1280px;height:720px;position:relative;overflow:hidden;page-break-after:always;background:var(--bg)}
.slide:last-child{page-break-after:auto}
.dark{background:var(--midnight);color:var(--ink-on-dark)}
.logo{position:absolute;top:36px;right:48px;width:118px}
.num{position:absolute;right:32px;bottom:22px;font-size:13px;color:var(--muted);font-weight:700}
.foot{position:absolute;left:64px;bottom:22px;font-size:13px;line-height:18px;color:var(--muted)}
.kick{position:absolute;left:64px;top:42px;font-size:13px;line-height:18px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--coral-deep)}
.t{position:absolute;left:64px;top:66px;max-width:1000px;font-weight:800;font-size:40px;line-height:48px;letter-spacing:-.02em}
.sub{position:absolute;left:64px;top:122px;max-width:900px;font-size:17px;line-height:25px;color:var(--muted)}
em{font-family:'Playfair',Georgia,serif;font-style:italic;font-weight:600;color:var(--coral-text);letter-spacing:0}
.dark em{color:var(--coral-on-dark)}
.card{position:absolute;background:var(--surface);border:1px solid var(--line);border-radius:16px}
.lbl{font-size:12px;line-height:16px;font-weight:800;text-transform:uppercase;letter-spacing:.1em;color:var(--muted)}
.ill{font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);background:#fff;border:1px solid var(--line);border-radius:999px;padding:3px 10px}
/* portada */
.cv-t{position:absolute;left:64px;top:214px;width:640px;font-size:52px;line-height:60px;font-weight:800;letter-spacing:-.025em}
.cv-k{position:absolute;left:64px;top:180px;font-size:13px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--coral-on-dark)}
.cv-s{position:absolute;left:64px;top:430px;width:560px;font-size:18px;line-height:27px;color:var(--muted-on-dark)}
.cv-f{position:absolute;left:64px;bottom:40px;font-size:14px;color:var(--muted-on-dark)}
.tile{position:absolute;width:96px;height:96px;border-radius:22px;display:flex;align-items:center;justify-content:center}
.tile.w{background:#fff}.tile.c{background:var(--coral)}.tile.n{background:#1B2342;border:1px solid var(--line-dark)}.tile.o{border:1.5px dashed #39426A}
/* lámina 2 · para quién */
.tier{position:absolute;left:64px;width:640px;height:104px;border-radius:16px;display:flex;align-items:center;gap:18px;padding:0 24px}
.tier .ic{width:56px;height:56px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.tier b{display:block;font-size:20px;line-height:26px;font-weight:800}.tier p{font-size:14.5px;line-height:21px;color:var(--muted)}
.tier.top{background:#fff;border:1px solid var(--line)} .tier.top .ic{background:#EEF1F8}
.tier.mid{background:var(--coral-soft);border:2px solid var(--coral)} .tier.mid .ic{background:var(--coral)} .tier.mid b{color:var(--coral-deep)}
.tier.bot{background:var(--midnight);color:#fff} .tier.bot .ic{background:#1B2342} .tier.bot p{color:var(--muted-on-dark)}
.conn{position:absolute;left:376px;width:2px;height:30px;background:var(--line)}
.conn span{position:absolute;left:14px;top:4px;white-space:nowrap;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.prom{position:absolute;left:760px;width:456px;display:flex;gap:14px;align-items:flex-start;padding:16px 0;border-bottom:1px solid var(--line)}
.prom:last-child{border-bottom:0}
.prom .ck{width:30px;height:30px;border-radius:50%;background:var(--coral-deep);display:flex;align-items:center;justify-content:center;flex:none}
.prom b{display:block;font-size:17px;line-height:23px}.prom p{font-size:14px;line-height:20px;color:var(--muted)}
/* lámina 3 · herramientas */
.tool{position:absolute;display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 16px 10px 10px;font-size:15px;font-weight:700;white-space:nowrap}
.tool .ic{width:38px;height:38px;border-radius:10px;background:#EEF1F8;display:flex;align-items:center;justify-content:center}
.hand{position:absolute;font-family:'Playfair',Georgia,serif;font-style:italic;font-weight:600;font-size:22px;color:var(--coral-text)}
.team{position:absolute;left:550px;top:370px;width:180px;height:180px;z-index:3;display:flex;align-items:flex-end;justify-content:center;padding-bottom:20px;font-weight:800;font-size:15px}
.team span{background:var(--coral-soft);border-radius:10px;padding:2px 8px;color:var(--coral-deep);text-align:center;line-height:20px}
/* lámina 4 · red */
.net{position:absolute;left:64px;top:150px;width:1152px;height:430px;border-radius:16px;background:#fff;border:1px solid var(--line);overflow:hidden}
.pain{position:absolute;top:600px;width:270px;display:flex;gap:10px;align-items:flex-start}
.pain .n{width:28px;height:28px;border-radius:50%;background:var(--midnight);color:#fff;font-size:13px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:none}
.pain b{display:block;font-size:15px;line-height:20px}.pain p{font-size:13px;line-height:18px;color:var(--muted)}
/* lámina 5 · hub */
.hubp{position:absolute;left:490px;top:158px;width:300px;height:64px;border-radius:16px;background:var(--midnight);display:flex;align-items:center;justify-content:center;gap:12px;color:#fff;font-weight:800;font-size:16px}
.hubp img{width:110px}
.areas{position:absolute;left:64px;top:262px;width:1152px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.ar{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 16px;height:356px}
.ar.sel{border:2px solid var(--coral);background:#fff}
.ar .ic{width:46px;height:46px;border-radius:12px;background:var(--coral-soft);display:flex;align-items:center;justify-content:center;margin-bottom:12px}
.ar h4{font-size:17px;line-height:22px;font-weight:800;margin-bottom:10px}
.ar li{list-style:none;font-size:14px;line-height:19px;padding:7px 0;border-top:1px solid var(--line);font-weight:600}
.ar li small{display:block;font-size:12px;line-height:16px;color:var(--muted);font-weight:500}
/* lámina 6 · antes / después */
.ftab{position:absolute;left:64px;top:170px;width:1152px}
.fhd,.fr{display:grid;grid-template-columns:230px 1fr 44px 1fr;column-gap:12px;align-items:center}
.fhd{font-size:12px;line-height:16px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.fhd span{padding-left:18px}.fhd .pm{color:var(--coral-deep)}
.fr{height:84px;border-top:1px solid var(--line)}
.fc{display:flex;align-items:center;gap:14px}
.fc .fn{width:32px;height:32px;border-radius:50%;background:var(--midnight);color:#fff;font-weight:800;font-size:15px;display:flex;align-items:center;justify-content:center;flex:none}
.fc b{font-size:18px;line-height:23px;font-weight:800}
.fh,.fp{display:flex;align-items:center;gap:14px;height:62px;border-radius:12px;padding:0 18px 0 14px;font-size:15px;line-height:20px}
.fh{background:#EBEDF3;color:var(--muted)}
.fp{background:#fff;border:1.5px solid var(--coral);color:var(--ink);font-weight:700}
.fh svg,.fp svg{flex:none}
.fa{text-align:center;color:var(--coral);font-weight:800;font-size:24px}
.fr.hot .fc .fn{background:var(--coral-deep)}.fr.hot .fc b{color:var(--coral-deep)}
.fr.hot .fh{background:var(--coral-soft);color:var(--coral-deep)}
/* lámina 7 · mockup */
.shot{position:absolute;left:64px;top:150px;width:860px;border-radius:16px;overflow:hidden;border:1px solid var(--line);line-height:0;background:#F5F6FA}
.shot img{width:100%}
.co{position:absolute;left:956px;width:260px;display:flex;gap:12px;align-items:flex-start}
.co .n{width:30px;height:30px;border-radius:50%;background:var(--coral);color:#fff;font-weight:800;font-size:14px;display:flex;align-items:center;justify-content:center;flex:none}
.co b{display:block;font-size:16px;line-height:21px}.co p{font-size:13.5px;line-height:19px;color:var(--muted)}
.pin{position:absolute;width:30px;height:30px;border-radius:50%;background:var(--coral);color:#fff;font-weight:800;font-size:14px;display:flex;align-items:center;justify-content:center;border:3px solid #fff}
/* lámina 8 · incluye */
.inc{position:absolute;left:64px;top:160px;width:700px;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.in{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px;height:140px}
.in .ic{width:42px;height:42px;border-radius:12px;background:var(--coral-soft);display:flex;align-items:center;justify-content:center;margin-bottom:10px}
.in b{display:block;font-size:16px;line-height:21px}.in p{font-size:13.5px;line-height:19px;color:var(--muted);margin-top:3px}
.val{position:absolute;left:796px;top:160px;width:420px;height:448px;border-radius:18px;background:var(--midnight);color:#fff;padding:34px 32px}
.val .lb{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--coral-on-dark)}
.val h3{font-size:34px;line-height:40px;font-weight:800;letter-spacing:-.02em;margin:14px 0 16px}
.val p{font-size:15.5px;line-height:23px;color:var(--muted-on-dark)}
.val .q{margin-top:22px;padding-top:18px;border-top:1px solid var(--line-dark);display:grid;gap:10px}
.val .q div{display:flex;gap:10px;font-size:14.5px;line-height:20px;color:var(--ink-on-dark)}
/* lámina 9 · arranque */
.tl{position:absolute;left:64px;top:190px;width:1152px;height:200px}
.tl .ln{position:absolute;left:30px;right:200px;top:28px;height:3px;background:var(--line)}
.tl .st{position:absolute;top:0;width:210px}
.tl .dot{width:58px;height:58px;border-radius:50%;background:#fff;border:2px solid var(--midnight);display:flex;align-items:center;justify-content:center}
.tl .st.hot .dot{background:var(--coral);border-color:var(--coral)}
.tl .st b{display:block;font-size:17px;line-height:22px;margin-top:14px}
.tl .st p{font-size:14px;line-height:20px;color:var(--muted);margin-top:4px}
.tl .st .w{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--coral-deep);margin-top:6px}
.loop{position:absolute;left:64px;top:470px;width:1152px;height:120px;border-radius:16px;background:#fff;border:1px solid var(--line);display:flex;align-items:center;gap:22px;padding:0 28px}
.loop .ic{width:54px;height:54px;border-radius:14px;background:var(--coral-soft);display:flex;align-items:center;justify-content:center;flex:none}
.loop b{display:block;font-size:18px;line-height:24px}.loop p{font-size:14.5px;line-height:21px;color:var(--muted)}
/* separador demo */
.demo-t{position:absolute;left:64px;top:200px;font-size:84px;line-height:92px;font-weight:800;letter-spacing:-.03em}
.demo-s{position:absolute;left:64px;top:318px;width:720px;font-size:20px;line-height:30px;color:var(--muted-on-dark)}
.demo-g{position:absolute;left:64px;top:480px;display:grid;grid-template-columns:repeat(12,88px);gap:10px}
.demo-g div{width:88px;height:88px;border-radius:22px;background:#1B2342;border:1px solid var(--line-dark);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;font-size:11px;font-weight:700;color:var(--muted-on-dark)}
.demo-g div.on{background:var(--coral);border-color:var(--coral);color:#fff}
/* cierre */
.end-t{position:absolute;left:64px;top:190px;width:1000px;font-size:54px;line-height:62px;font-weight:800;letter-spacing:-.025em}
.end-s{position:absolute;left:64px;top:360px;width:720px;font-size:19px;line-height:28px;color:var(--muted-on-dark)}
.end-c{position:absolute;left:64px;top:500px;font-size:17px;line-height:26px}
.end-c small{display:block;font-size:14px;color:var(--muted-on-dark)}
/* ===== captura (solo pantalla) ===== */
.cap .tag{position:absolute;left:64px;top:122px;display:flex;gap:10px;align-items:center;font-size:14px;color:var(--muted)}
.frm{position:absolute;left:64px;top:160px;width:760px}
.fld{margin-bottom:16px}
.fld>label{display:block;font-size:12px;line-height:16px;font-weight:800;text-transform:uppercase;letter-spacing:.1em;color:var(--muted);margin-bottom:7px}
.nums{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.nb{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 14px}
.nb span{display:block;font-size:12.5px;color:var(--muted);font-weight:700}
.nb input{width:100%;border:0;outline:0;font:800 26px/34px 'Manrope';color:var(--ink);background:transparent}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{border:1.5px solid var(--line);background:#fff;border-radius:999px;padding:6px 14px;font:700 14px/20px 'Manrope';color:var(--ink);cursor:pointer;user-select:none}
.chip.on{border-color:var(--coral);background:var(--coral-soft);color:var(--coral-deep)}
.hrs{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
.hr{background:#fff;border:1px solid var(--line);border-radius:12px;padding:9px 12px}
.hr span{display:block;font-size:12.5px;line-height:16px;color:var(--muted);font-weight:700;height:32px}
.hr input{width:100%;border:0;outline:0;font:800 22px/30px 'Manrope';background:transparent;color:var(--ink)}
.hr i{font-style:normal;font-size:12px;color:var(--muted)}
.txt{width:100%;border:1px solid var(--line);border-radius:12px;padding:10px 14px;font:600 15px/21px 'Manrope';color:var(--ink);background:#fff;outline:0;resize:none}
.txt:focus,.nb:focus-within,.hr:focus-within{border-color:var(--coral)}
.side{position:absolute;left:856px;top:160px;width:360px;height:520px;border-radius:18px;background:var(--midnight);color:#fff;padding:26px 26px}
.side .lb{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--coral-on-dark)}
.side .big{font-size:60px;line-height:64px;font-weight:800;letter-spacing:-.03em;margin-top:10px}
.side .big small{font-size:20px;font-weight:700;color:var(--muted-on-dark);letter-spacing:0}
.side .row{display:flex;justify-content:space-between;font-size:14.5px;padding:9px 0;border-top:1px solid var(--line-dark);color:var(--muted-on-dark)}
.side .row b{color:#fff}
.side .txt{background:#121935;border-color:var(--line-dark);color:#fff;margin-top:8px}
.side .note{font-size:12.5px;line-height:18px;color:var(--muted-on-dark);margin-top:10px}

/* hub radial (línea gráfica de propiman.com) */
.kc{position:absolute;left:0;right:0;top:34px;text-align:center;font-size:13px;line-height:18px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--coral-deep)}
.kc:before,.kc:after{content:"";display:inline-block;width:22px;height:1.5px;background:var(--coral);vertical-align:middle;margin:0 12px}
.tc{position:absolute;left:0;right:0;top:58px;text-align:center;font-weight:800;font-size:40px;line-height:48px;letter-spacing:-.02em}
.fc2{position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:15px;line-height:22px;color:var(--muted)}
.fc2 b{color:var(--coral-deep)}
.hp{position:absolute;transform:translate(-50%,-50%);display:flex;align-items:center;gap:7px;white-space:nowrap;background:#fff;border-radius:100px}
.hp.p1{border:1.5px solid rgba(255,91,110,.35);padding:8px 16px;font-size:15px;line-height:20px;font-weight:800;color:var(--midnight)}
.hp.p2{border:1px solid #E0E3EB;padding:5px 12px;font-size:12.5px;line-height:17px;font-weight:700;color:#5F6780}
.hubicon{position:absolute;width:44px;height:56px}
@media print{.cap,.ui{display:none!important}}
'''

# ---------------------------------------------------------------- láminas
def head(k, t, sub=None, logo=True):
    h = f'<div class="kick">{k}</div><div class="t">{t}</div>'
    if sub: h += f'<div class="sub">{sub}</div>'
    if logo: h += '<img class="logo" src="img/propiman-logo.png" alt="Propiman">'
    return h

JOIN = '<div class="join ui"><div class="qr"></div><div><b>Responda desde su celular</b><span>Escanee el código o abra</span><span class="url"></span></div></div>'
def s_portada(live=False):
    tiles = [("w","bill",0,0),("c","chat",1,0),("o",None,2,0),
             ("n","bank",0,1),("w","spark",1,1),("c","vote",2,1),
             ("o",None,0,2),("n","wrench",1,2),("w","chart",2,2)]
    tt = ''
    for kind,ic,cx,cy in tiles:
        col = "#fff" if kind=="c" else (CORAL if kind=="n" else (DEEP if kind=="w" else "#39426A"))
        inner = ico(ic,col,40) if ic else ''
        tt += f'<div class="tile {kind}" style="left:{800+cx*124}px;top:{150+cy*124}px">{inner}</div>'
    return f'''<section class="slide dark" data-title="Portada">
<img style="position:absolute;left:64px;top:56px;width:150px" src="img/propiman-logo-white.png" alt="Propiman">
<div class="cv-k">Para administradoras de propiedad horizontal</div>
<div class="cv-t">Menos trabajo repetitivo, más <em>control</em> de sus copropiedades</div>
<div class="cv-s">La herramienta de su equipo: usted conserva la relación con cada copropiedad y la plataforma se encarga de lo repetitivo.</div>
{tt}
<div class="cv-f">Diciembre de 2026 · Juan Camilo Zapata y Daniel Restrepo</div>{JOIN if live else ""}</section>'''

def s_quien():
    return f'''<section class="slide" data-title="Para quién trabajamos" data-key="q-confianza">
{head("Antes de empezar", "Trabajamos para las administradoras, <em>no en su lugar</em>")}
<div class="tier top" style="top:170px"><div class="ic">{ico("build",NAVY,28)}</div><div><b>Sus copropiedades</b><p>Consejos, residentes y propietarios: la relación es suya.</p></div></div>
<div class="conn" style="top:274px"><span>Usted administra</span></div>
<div class="tier mid" style="top:304px"><div class="ic">{ico("team","#fff",28)}</div><div><b>Su administradora y su equipo</b><p>Deciden, firman, responden ante el consejo y la asamblea.</p></div></div>
<div class="conn" style="top:408px"><span>Propiman le quita lo repetitivo</span></div>
<div class="tier bot" style="top:438px"><div class="ic">{ico("spark",CORAL,28)}</div><div><b>Propiman, la herramienta</b><p>Factura, concilia, responde a residentes y le prepara los informes.</p></div></div>
<div class="prom" style="top:166px"><div class="ck">{ico("check","#fff",16,3)}</div><div><b>No somos una administradora</b><p>No administramos copropiedades ni competimos por sus clientes.</p></div></div>
<div class="prom" style="top:262px"><div class="ck">{ico("check","#fff",16,3)}</div><div><b>Su equipo decide</b><p>Cuando un residente necesita a una persona, el asistente le pasa el caso a su equipo.</p></div></div>
<div class="prom" style="top:358px"><div class="ck">{ico("check","#fff",16,3)}</div><div><b>Sus datos, de su organización</b><p>Cada copropiedad recauda en su propia cuenta; los fondos nunca se mezclan.</p></div></div>
<div class="prom" style="top:454px;border-bottom:0"><div class="ck">{ico("check","#fff",16,3)}</div><div><b>Más copropiedades, mismo equipo</b><p>El tiempo que se libera es capacidad para crecer o atender mejor.</p></div></div>
<div class="num">2</div></section>'''

def nudo(fuentes, cx=640, cy=460):
    """Centro de la lámina 3: los hilos de cada herramienta entran al círculo y se enredan en un nudo;
    el anillo vibra. Metáfora: todo termina amarrado a mano por el equipo (tensión, sobrecarga)."""
    import math
    ky=cy-22
    pts=[]
    for k in range(0,1441):
        t=k/1440*8*math.pi
        r=40*(0.55+0.22*math.sin(2.7*t+0.4)+0.15*math.sin(4.3*t+1.3)+0.08*math.sin(7.9*t))
        ang=t+0.35*math.sin(1.3*t)
        pts.append((cx+r*math.cos(ang), ky+r*0.72*math.sin(ang)))
    d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    hilos=''
    for (fx,fy) in fuentes:
        ang=math.atan2(fy-ky, fx-cx)
        x1,y1=cx+88*math.cos(ang), cy+88*math.sin(ang)
        x2,y2=cx+30*math.cos(ang), ky+22*math.sin(ang)
        mx,my=(x1+x2)/2+8*math.sin(ang*3), (y1+y2)/2+8*math.cos(ang*3)
        hilos+=f'<path d="M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}"/>'
    marks=''
    for a in (-128,-52,36,152,214,322):
        ra=math.radians(a)
        for off in (0,9):
            r1,r2=100+off,110+off
            marks+=f'<line x1="{cx+r1*math.cos(ra):.1f}" y1="{cy+r1*math.sin(ra):.1f}" x2="{cx+r2*math.cos(ra):.1f}" y2="{cy+r2*math.sin(ra):.1f}" opacity="{1 if off==0 else .45}"/>'
    return (f'<svg style="position:absolute;left:0;top:0;z-index:2;pointer-events:none" width="1280" height="720">'
            f'<circle cx="{cx}" cy="{cy}" r="90" fill="#FFE9EC" stroke="#FF5B6E" stroke-width="2"/>'
            f'<circle cx="{cx+4}" cy="{cy-3}" r="90" fill="none" stroke="#FF5B6E" stroke-width="1.2" opacity=".35"/>'
            f'<circle cx="{cx-3}" cy="{cy+4}" r="94" fill="none" stroke="#FF5B6E" stroke-width="1" opacity=".2"/>'
            f'<g fill="none" stroke="#FF5B6E" stroke-width="1.3" stroke-linecap="round" opacity=".7">{hilos}</g>'
            f'<path d="{d}" fill="none" stroke="#C62F45" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g stroke="#FF5B6E" stroke-width="2.4" stroke-linecap="round">{marks}</g></svg>')

def s_herramientas():
    tools = [("excel","Excel de cartera",90,190,-3),("bill","Software de facturación",330,170,2),("calc","Programa contable",640,178,-2),
             ("chat","WhatsApp personal",930,196,3),("bank","Portal del banco",120,300,2),("paper","Extractos en PDF",880,320,-2),
             ("mail","Correo",210,420,-2),("list","Tareas en otra app",880,440,2),("folder","Actas en carpetas",110,530,1),
             ("phone","Llamadas de residentes",340,560,-1),("book","Libro de portería",770,560,2),("paper","Planillas en papel",980,540,-3)]
    tt = ''.join(f'<div class="tool" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><div class="ic">{ico(i,NAVY,22)}</div>{n}</div>' for i,n,x,y,r in tools)
    # flechas tenues hacia el equipo
    arrows = ''
    for _,_,x,y,_ in tools:
        arrows += f'<line x1="{x+90}" y1="{y+30}" x2="640" y2="434" />'
    svg = f'<svg style="position:absolute;left:0;top:0" width="1280" height="720"><g stroke="#C9CEDC" stroke-width="1.5" stroke-dasharray="3 6">{arrows}</g></svg>'
    return f'''<section class="slide" data-title="Una herramienta por necesidad" data-key="q-herramientas">
{head("Así se trabaja hoy", "Una herramienta para <em>cada</em> necesidad")}
{svg}{tt}
{nudo([(x+90,y+30) for _,_,x,y,_ in tools])}<div class="team"><span>Su equipo<br>lo une a mano</span></div>
<div class="hand" style="left:700px;top:120px">…y nada habla con nada</div>
<div class="num">3</div></section>'''

def s_red():
    # izquierda: copropiedades; derecha: su equipo; centro: herramientas con caminos cruzados
    L = [(110,110),(110,215),(110,320)]
    R = (1040,215)
    T = [("bank",420,70),("excel",620,140),("chat",420,215),("mail",620,290),("calc",420,360),("paper",780,215)]
    paths = ''
    pairs = [(0,0),(0,2),(1,2),(1,1),(2,4),(2,3),(0,3),(1,5)]
    for li,ti in pairs:
        lx,ly = L[li]; _,tx,ty = T[ti]
        paths += f'<path d="M{lx+40} {ly} C{lx+180} {ly} {tx-140} {ty} {tx-26} {ty}"/>'
    for _,tx,ty in T:
        paths += f'<path d="M{tx+26} {ty} C{tx+160} {ty} {R[0]-180} {R[1]} {R[0]-46} {R[1]}"/>'
    paths += '<path d="M646 140 C700 120 760 180 754 215"/><path d="M446 360 C560 420 700 330 594 290"/>'
    nodes = ''
    for i,(x,y) in enumerate(L):
        nodes += f'<g transform="translate({x-40},{y-26})"><rect width="80" height="52" rx="12" fill="#EEF1F8"/><g transform="translate(28,14)">{ico("build",NAVY,24)}</g></g>'
    for ic,x,y in T:
        nodes += f'<g transform="translate({x-26},{y-26})"><rect width="52" height="52" rx="14" fill="#fff" stroke="{LINE}" stroke-width="1.5"/><g transform="translate(14,14)">{ico(ic,MUTED,24)}</g></g>'
    nodes += f'<g transform="translate({R[0]-46},{R[1]-46})"><circle cx="46" cy="46" r="46" fill="{"#FFE9EC"}" stroke="{CORAL}" stroke-width="2"/><g transform="translate(29,29)">{ico("team",DEEP,34)}</g></g>'
    labels = (f'<text x="70" y="390" class="nl">Sus copropiedades</text><text x="1000" y="300" class="nl">Su equipo</text>'
              f'<g transform="translate(470,395)"><rect width="230" height="28" rx="8" fill="#FFE9EC"/><text x="12" y="19" class="nl2">Cada dato pasa por varias manos</text></g>')
    pains = [("Conciliar a mano","Extracto contra pagos, línea por línea."),("Cartera en Excel","Se desactualiza apenas se cierra."),
             ("Residentes a toda hora","Saldos y quejas por el WhatsApp personal."),("Informes a última hora","El consejo pide cifras que nadie tiene listas.")]
    pp = ''.join(f'<div class="pain" style="left:{64+i*290}px"><div class="n">{i+1}</div><div><b>{a}</b><p>{b}</p></div></div>' for i,(a,b) in enumerate(pains))
    return f'''<section class="slide" data-title="El método de hoy" data-key="q-dolores">
{head("El método de hoy", "Todo pasa por las manos de <em>su equipo</em>")}
<div class="net"><svg width="1152" height="430" viewBox="0 0 1152 430"><style>.nl{{font:800 14px Manrope;fill:{NAVY}}}.nl2{{font:700 13px Manrope;fill:{DEEP}}}</style>
<g fill="none" stroke="#B9C0D3" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round">{paths}</g>{nodes}{labels}</svg></div>
{pp}<div class="num">4</div></section>'''

# Hub radial: misma línea gráfica que propiman.com (sección "La plataforma").
# Posiciones = las de la web (contenedor 1012×769, centro ≈ 506,385), escaladas a la lámina.
HUB_P = [("Pagos","card",506,204),("WhatsApp Bot","chat",705,272),("Conciliación","bank",755,425),("Asistente IA","spark",617,547),
         ("Asambleas","vote",395,547),("PQR","paper",257,425),("Mantenimiento","wrench",307,272)]
HUB_S = [("Portería","lock",417,66),("Finanzas en tiempo real","chart",595,66),("Comunicaciones","mega",759,121),("Multas","shield",878,222),
         ("Consumos","refresh",934,350),("Reservas","cal",915,485),("Paquetería","inbox",826,603),("Documentos","paper",681,682),
         ("Equipos","wrench",506,710),("Contratistas","team",331,682),("Cotizaciones","calc",186,603),("Contratos","book",97,485),
         ("Edificios","build",78,350),("Inmuebles","build",134,222),("Residentes","user",253,121)]
HC = (640, 408)
def hub_xy(x, y): return (HC[0] + (x-506)*1.10, HC[1] + (y-385)*0.70)

def hub_svg(w, h, animated, ox=0, oy=0):
    cx, cy = HC[0]-ox, HC[1]-oy
    lines = ''; dots = ''
    for n,(name,ic,x,y) in enumerate(HUB_P + HUB_S):
        X, Y = hub_xy(x, y); X -= ox; Y -= oy
        lines += f'<line x1="{cx}" y1="{cy}" x2="{X:.1f}" y2="{Y:.1f}"/>'
        if animated and n < len(HUB_P):
            dots += (f'<circle r="3.2" fill="{CORAL}" opacity="0"><animateMotion dur="3.2s" begin="{n*0.45:.2f}s" repeatCount="indefinite" path="M {X:.1f} {Y:.1f} L {cx} {cy}"/>'
                     f'<animate attributeName="opacity" values="0;.85;.85;0" keyTimes="0;.15;.75;1" dur="3.2s" begin="{n*0.45:.2f}s" repeatCount="indefinite"/></circle>')
    rings = (f'<circle cx="{cx}" cy="{cy}" r="94" fill="{CORAL}" fill-opacity=".03"/><circle cx="{cx}" cy="{cy}" r="80" fill="{CORAL}" fill-opacity=".06"/>'
             f'<circle cx="{cx}" cy="{cy}" r="66" fill="#fff" stroke="url(#hubRing)" stroke-width="2"/>')
    return (f'<svg class="hubsvg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:{ox}px;top:{oy}px">'
            f'<defs><linearGradient id="hubGrad" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="{h}"><stop offset="0" stop-color="#FF5B6E"/><stop offset="1" stop-color="#4B5AE4"/></linearGradient>'
            f'<linearGradient id="hubRing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF5B6E" stop-opacity=".55"/><stop offset="1" stop-color="#4B5AE4" stop-opacity=".4"/></linearGradient></defs>'
            f'<g stroke="url(#hubGrad)" stroke-width="1.5" stroke-dasharray="3 7" opacity=".65">{lines}</g>{rings}{dots}</svg>')

def hub_pills(ox=0, oy=0):
    out = ''
    for name,ic,x,y in HUB_P:
        X, Y = hub_xy(x, y)
        out += f'<div class="hp p1" style="left:{X-ox:.0f}px;top:{Y-oy:.0f}px">{ico(ic,CORAL,16,2)}{name}</div>'
    for name,ic,x,y in HUB_S:
        X, Y = hub_xy(x, y)
        out += f'<div class="hp p2" style="left:{X-ox:.0f}px;top:{Y-oy:.0f}px">{ico(ic,"#5F6780",13,2)}{name}</div>'
    out += f'<img class="hubicon" src="img/propiman_icon.png" alt="Propiman" style="left:{HC[0]-ox-22}px;top:{HC[1]-oy-28}px">'
    return out

def s_hub(animated=False):
    return f'''<section class="slide" data-title="Un solo lugar" data-key="q-modulos">
<div class="kc">La plataforma</div>
<div class="tc">22 módulos. <em>Un solo lugar.</em></div>
{hub_svg(1280, 720, animated)}{hub_pills()}
<div class="fc2">Todo lo que hoy vive en Excel, chats y programas sueltos, conectado, <b>con su equipo en el centro</b>.</div>
<div class="num">5</div></section>'''

def s_antes():
    rows = [("bill","Facturar","Cuentas de cobro armadas a mano cada mes","Cuenta de cobro por coeficiente, con intereses bien calculados",False),
            ("bank","Recaudar","El extracto se revisa línea por línea","La IA lee el extracto y cruza cada pago",True),
            ("chart","Cartera","Un Excel que se desactualiza","Cartera y mora al día, por copropiedad",False),
            ("chat","Residentes","El WhatsApp personal, a toda hora","Asistente 24/7 que cobra, radica y pasa a su equipo lo que necesita una persona",False),
            ("vote","Consejo","Informes armados a última hora","Pregúntele al asistente y reciba el informe en PDF o Excel",False)]
    rr = ''
    for i,(ic,a,h,p,hot) in enumerate(rows):
        rr += (f'<div class="fr{" hot" if hot else ""}"><div class="fc"><div class="fn">{i+1}</div><b>{a}</b></div>'
               f'<div class="fh">{ico(ic,DEEP if hot else MUTED,22)}{h}</div><div class="fa">→</div>'
               f'<div class="fp">{ico(ic,DEEP,22)}{p}</div></div>')
    return f'''<section class="slide" data-title="Antes y después" data-key="q-antes">
{head("El día de su equipo", "Lo mismo de siempre, <em>sin la parte manual</em>")}
<div class="ftab"><div class="fhd"><span></span><span>Hoy</span><span></span><span class="pm">Con Propiman</span></div>{rr}</div>
<div class="num">6</div></section>'''

def s_mock():
    return f'''<section class="slide" data-title="Así se ve">
{head("Así se ve", "Pregúntele a la plataforma <em>como a una persona</em>")}
<div class="shot"><img src="img/plataforma_ia.jpg" alt="Panel de Propiman con asistente IA"></div>
<div class="pin" style="left:262px;top:236px">1</div><div class="pin" style="left:800px;top:226px">2</div><div class="pin" style="left:700px;top:310px">3</div>
<div class="co" style="top:180px"><div class="n">1</div><div><b>El residente paga por WhatsApp</b><p>Pregunta cuánto debe y paga con PSE o tarjeta desde el mismo chat.</p></div></div>
<div class="co" style="top:300px"><div class="n">2</div><div><b>La cartera se concilia sola</b><p>El pago entra y el saldo de la unidad se actualiza.</p></div></div>
<div class="co" style="top:420px"><div class="n">3</div><div><b>Su equipo pide el informe</b><p>"Genérame el informe de mora" y lo tiene listo para el consejo.</p></div></div>
<div class="ill" style="position:absolute;left:64px;top:540px">Ejemplo ilustrativo · datos ficticios</div>
<div class="num">7</div></section>'''

def s_incluye():
    items = [("spark","La plataforma completa","Los módulos que su operación necesita, para todo su equipo."),
             ("chat","Asistente y bot de WhatsApp","Para sus residentes y para su equipo, 24/7."),
             ("refresh","Migración de sus datos","Copropiedades, unidades, cartera y documentos, por fases."),
             ("team","Capacitación y acompañamiento","Su equipo aprende con sus propios casos."),
             ("rocket","Mejoras continuas","Nuevos módulos y ajustes a medida que la plataforma crece."),
             ("hand","Soporte cercano","Personas que conocen la operación de una administradora.")]
    ii = ''.join(f'<div class="in"><div class="ic">{ico(i,DEEP,22)}</div><b>{a}</b><p>{b}</p></div>' for i,a,b in items)
    return f'''<section class="slide" data-title="Qué incluye">
{head("El servicio", "¿Qué incluye <em>el servicio</em>?")}
<div class="inc">{ii}</div>
<div class="val"><div class="lb">El valor</div><h3>Lo definimos <em>con usted</em></h3>
<p>Hoy no traemos una tarifa. Queremos entender primero cómo opera su administradora para que el valor tenga sentido para usted.</p>
<div class="q"><div>{ico("check",CORAL,18,3)}Cuántas copropiedades y unidades maneja</div><div>{ico("check",CORAL,18,3)}Qué herramientas usa hoy</div><div>{ico("check",CORAL,18,3)}Dónde se le va el tiempo a su equipo</div></div></div>
<div class="num">8</div></section>'''

def s_arranque():
    st = [("cal","Diagnóstico","Conocemos su operación y elegimos los módulos.","Al inicio",False),
          ("refresh","Migración","Datos en 3 fases: lo indispensable, el gobierno y lo financiero.","Por fases",False),
          ("route","Mes en paralelo","Propiman al lado de su sistema actual, cuadrando cifras.","Un mes",True),
          ("rocket","Arranque","Su equipo opera en Propiman con acompañamiento.","Go-live",False),
          ("heart","Acompañamiento","Ajustes, nuevos módulos y soporte continuo.","Siempre",False)]
    ss = ''
    for i,(ic,a,b,w,hot) in enumerate(st):
        ss += f'<div class="st{" hot" if hot else ""}" style="left:{i*236}px"><div class="dot">{ico(ic,"#fff" if hot else NAVY,24)}</div><b>{a}</b><p>{b}</p><div class="w">{w}</div></div>'
    return f'''<section class="slide" data-title="Así arrancamos">
{head("La implementación", "Así arrancamos, <em>sin frenar su operación</em>")}
<div class="tl"><div class="ln"></div>{ss}</div>
<div class="loop"><div class="ic">{ico("shield",DEEP,28)}</div><div><b>Nada cambia de golpe</b><p>Durante el mes en paralelo su sistema actual sigue funcionando. Pasamos al siguiente paso solo cuando las cifras cuadran y su equipo está listo.</p></div></div>
<div class="num">9</div></section>'''

def s_demo():
    g = [("bill","Recaudo",False),("bank","Conciliación",False),("chart","Finanzas",False),("spark","Asistente IA",True),
         ("chat","WhatsApp",True),("mega","Comunicados",False),("inbox","PQR",False),("vote","Asambleas",False),
         ("shield","Multas",False),("cal","Reservas",False),("wrench","Mantenimiento",False),("build","Unidades",False)]
    gg = ''.join(f'<div class="{"on" if on else ""}">{ico(i,"#fff" if on else CORAL,30)}{n}</div>' for i,n,on in g)
    return f'''<section class="slide dark" data-title="Demo en vivo">
<img style="position:absolute;left:64px;top:56px;width:150px" src="img/propiman-logo-white.png" alt="Propiman">
<div class="demo-t">¡Veámoslo <em>en vivo</em>!</div>
<div class="demo-s">Un recorrido por la plataforma con una copropiedad de ejemplo: del cobro al informe para el consejo.</div>
<div class="demo-g">{gg}</div></section>'''

def s_cierre(n):
    return f'''<section class="slide dark" data-title="Cierre" data-key="fin">
<img style="position:absolute;left:64px;top:56px;width:150px" src="img/propiman-logo-white.png" alt="Propiman">
<div class="end-t">Sus copropiedades siguen siendo <em>suyas</em>. Lo repetitivo, ya no.</div>
<div class="end-s">Gracias por su tiempo y por contarnos cómo trabaja su administradora. Con lo que hablamos hoy le proponemos el siguiente paso.</div>
<div class="end-c"><b>Juan Camilo Zapata y Daniel Restrepo</b><small>Cofundadores · Propiman</small><small style="margin-top:14px;color:var(--coral-on-dark)">propiman.com</small></div>
<div class="num" style="color:var(--muted-on-dark)">{n}</div></section>'''

# ---- láminas de captura (solo en la versión para proyectar)
TOOLS = ["Software de facturación","Programa contable","Excel","WhatsApp personal","Correo","Portal del banco","Tareas (ClickUp u otra)","Papel y planillas","Otra"]
TASKS = [("h_fact","Facturación"),("h_conc","Recaudo y conciliación"),("h_cart","Cartera y cobro"),("h_res","Residentes y PQR"),("h_inf","Informes al consejo")]
def chips(group, opts, multi=True, maxn=0):
    return f'<div class="chips" data-group="{group}" data-multi="{1 if multi else 0}" data-max="{maxn}">' + ''.join(f'<span class="chip" data-v="{o}">{o}</span>' for o in opts) + '</div>'

def s_cap1():
    hrs = ''.join(f'<div class="hr"><span>{n}</span><input data-k="{k}" type="number" min="0" placeholder="0"><i>horas por semana</i></div>' for k,n in TASKS)
    return f'''<section class="slide cap" data-title="Captura · su operación">
{head("Para entenderle mejor", "Diseñemos juntos <em>su operación</em>")}
<div class="tag"><span class="ill">Lo llenamos juntos</span>Nada de esto se comparte por fuera de Propiman.</div>
<div class="frm">
<div class="fld"><label>Su administradora</label><div class="nums">
<div class="nb"><span>Copropiedades</span><input data-k="copropiedades" type="number" min="0" placeholder="0"></div>
<div class="nb"><span>Unidades en total</span><input data-k="unidades" type="number" min="0" placeholder="0"></div>
<div class="nb"><span>Personas en el equipo</span><input data-k="personas" type="number" min="0" placeholder="0"></div>
<div class="nb"><span>Zona</span><input data-k="zona" type="text" placeholder="Bello…" style="font-size:20px"></div></div></div>
<div class="fld"><label>Lo que usa hoy</label>{chips("herramientas",TOOLS)}</div>
<div class="fld"><label>Horas de su equipo, por semana</label><div class="hrs">{hrs}</div></div>
<div class="fld"><label>Lo que más le quita tiempo o le duele</label><textarea class="txt" data-k="dolor" rows="2" placeholder="En sus palabras…"></textarea></div>
</div>
<div class="side"><div class="lb">Tiempo en tareas repetitivas</div>
<div class="big"><span id="o_mes">0</span> <small>h al mes</small></div>
<div class="row" style="margin-top:14px"><span>Por copropiedad</span><b><span id="o_cop">–</span> h/mes</b></div>
<div class="row"><span>Por persona del equipo</span><b><span id="o_per">–</span> h/mes</b></div>
<div class="row"><span>Unidades por persona</span><b id="o_upp">–</b></div>
<div class="lb" style="margin-top:22px">Si recuperara ese tiempo, lo usaría en…</div>
<textarea class="txt" data-k="tiempo_libre" rows="2" placeholder="Más copropiedades, atención, visitas…"></textarea>
<div class="note">Cálculo: horas por semana × 4,3. Es una referencia para la conversación, no una promesa.</div></div>
</section>'''

MODS = ["Recaudo por WhatsApp","Conciliación con IA","Cartera en tiempo real","Asistente IA e informes","Bot para residentes","Comunicados","PQR","Multas","Reservas","Mantenimiento","Asambleas"]
def s_cap2():
    return f'''<section class="slide cap" data-title="Captura · el valor">
{head("Su mirada", "¿Cuánto <em>vale</em> esto para su administradora?")}
<div class="tag"><span class="ill">Lo llenamos juntos</span>No hay respuestas correctas: queremos entender su lógica.</div>
<div class="frm">
<div class="fld"><label>Lo que más valor le daría (hasta 3)</label>{chips("top3",MODS,True,3)}</div>
<div class="fld"><label>Hoy paga en herramientas, al mes</label><input class="txt" data-k="gasto_hoy" type="text" placeholder="$ … al mes · ¿en qué?"></div>
<div class="fld"><label>¿Quién lo paga hoy?</label>{chips("quien_paga",["La copropiedad","La administradora","Mixto"],False)}</div>
<div class="fld"><label>¿Cómo preferiría pagar algo así?</label>{chips("forma_pago",["Por unidad","Por copropiedad","Tarifa fija mensual","Lo traslada a la copropiedad"],False)}</div>
<div class="fld"><label>¿Cuánto estaría dispuesto a pagar?</label><input class="txt" data-k="disposicion" type="text" placeholder="En sus palabras, con la unidad que le parezca natural"></div>
</div>
<div class="side"><div class="lb">Lo que le frenaría</div>
<textarea class="txt" data-k="frenos" rows="4" placeholder="Migración, costo, el equipo, el consejo…"></textarea>
<div class="lb" style="margin-top:20px">El siguiente paso</div>
<div style="margin-top:10px">{chips("siguiente",["Demo con su equipo","Piloto con una copropiedad","Lo pensamos","No por ahora"],False)}</div>
<div class="lb" style="margin-top:20px">¿A quién más le serviría?</div>
<textarea class="txt" data-k="referidos" rows="2" placeholder="Otra administradora que conozca…"></textarea>
</div></section>'''

# ---------------------------------------------------------------- UI de pantalla
UI_CSS = '''
html.screen,html.screen body{background:#05081A;height:100%;overflow:hidden}
html.screen .slide{position:absolute;left:50%;top:50%;transform-origin:center center;display:none}
html.screen .slide.on{display:block}
.ui{position:fixed;z-index:10;font:600 13px/18px Manrope,system-ui;color:#C9CEDC}
.bar{left:12px;bottom:10px;display:flex;gap:8px;align-items:center;opacity:.18;transition:opacity .2s}
.bar:hover,.bar:focus-within{opacity:1}
.bar input,.bar button{font:700 13px/18px Manrope,system-ui;border-radius:8px;border:1px solid #39426A;background:#121935;color:#EEF1F8;padding:6px 10px}
.bar button{cursor:pointer}.bar button:hover{border-color:#FF5B6E}
.drawer{right:0;top:0;bottom:0;width:380px;background:#0D132D;border-left:1px solid #252E52;padding:18px;display:none;flex-direction:column;gap:10px}
.drawer.on{display:flex}
.drawer b{color:#FF7A8A;font-size:12px;letter-spacing:.1em;text-transform:uppercase}
.drawer textarea{flex:1;background:#121935;border:1px solid #252E52;border-radius:10px;color:#EEF1F8;font:500 14px/21px Manrope;padding:12px;resize:none;outline:0}
.toast{left:50%;top:16px;transform:translateX(-50%);background:#FF5B6E;color:#fff;border-radius:10px;padding:8px 14px;display:none}
'''
UI_HTML = '''<div class="ui bar"><input id="who" list="whos" placeholder="Administradora" style="width:170px"><datalist id="whos"><option value="José Daniel"><option value="Administradora 2"></datalist>
<span id="cnt"></span><button id="bN" title="N">Notas</button><button id="bE">Exportar insights</button><button id="bF" title="F">Pantalla completa</button></div>
<div class="ui drawer" id="dr"><b>Notas · <span id="dt"></span></b><textarea id="nt" placeholder="Lo que diga durante esta lámina…"></textarea><small>Esc para cerrar. Se guarda solo, por administradora.</small></div>
<div class="ui toast" id="ts"></div>'''
JS = r'''
document.documentElement.classList.add('screen');
const S=[...document.querySelectorAll('.slide')];let i=0;
function fit(){const k=Math.min(innerWidth/1280,innerHeight/720);S.forEach(s=>s.style.transform=`translate(-50%,-50%) scale(${k})`)}
function go(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>s.classList.toggle('on',j===i));
 document.getElementById('cnt').textContent=(i+1)+' / '+S.length;document.getElementById('dt').textContent=S[i].dataset.title;
 document.getElementById('nt').value=(st().notas||{})[S[i].dataset.title]||'';location.hash=i+1}
const who=document.getElementById('who');who.value=localStorage.getItem('pm-who')||'José Daniel';
const key=()=>'pm-captura::'+(who.value.trim()||'sin nombre');
function st(){try{return JSON.parse(localStorage.getItem(key()))||{}}catch(e){return {}}}
function save(o){o.actualizado=new Date().toISOString();localStorage.setItem(key(),JSON.stringify(o))}
function load(){const o=st();document.querySelectorAll('[data-k]').forEach(e=>e.value=o[e.dataset.k]||'');
 document.querySelectorAll('.chips').forEach(c=>{const v=o[c.dataset.group]||[];c.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',v.includes(x.dataset.v)))});calc();go(i)}
who.addEventListener('change',()=>{localStorage.setItem('pm-who',who.value);load()});
document.querySelectorAll('[data-k]').forEach(e=>e.addEventListener('input',()=>{const o=st();o[e.dataset.k]=e.value;save(o);calc()}));
document.querySelectorAll('.chips').forEach(c=>c.addEventListener('click',ev=>{const x=ev.target.closest('.chip');if(!x)return;
 const multi=c.dataset.multi==='1',max=+c.dataset.max;let on=[...c.querySelectorAll('.chip.on')];
 if(!multi){on.forEach(y=>y!==x&&y.classList.remove('on'))}else if(!x.classList.contains('on')&&max&&on.length>=max){toast('Máximo '+max);return}
 x.classList.toggle('on');const o=st();o[c.dataset.group]=[...c.querySelectorAll('.chip.on')].map(y=>y.dataset.v);save(o)}));
const nt=document.getElementById('nt');nt.addEventListener('input',()=>{const o=st();o.notas=o.notas||{};o.notas[S[i].dataset.title]=nt.value;save(o)});
function n(k){const e=document.querySelector(`[data-k="${k}"]`);return parseFloat(e&&e.value)||0}
function fmt(x){return x?Math.round(x).toLocaleString('es-CO'):'–'}
function calc(){const sem=['h_fact','h_conc','h_cart','h_res','h_inf'].reduce((a,k)=>a+n(k),0),mes=sem*4.3;
 document.getElementById('o_mes').textContent=Math.round(mes).toLocaleString('es-CO');
 document.getElementById('o_cop').textContent=n('copropiedades')?fmt(mes/n('copropiedades')):'–';
 document.getElementById('o_per').textContent=n('personas')?fmt(mes/n('personas')):'–';
 document.getElementById('o_upp').textContent=n('personas')&&n('unidades')?fmt(n('unidades')/n('personas')):'–';return mes}
function toast(t){const e=document.getElementById('ts');e.textContent=t;e.style.display='block';clearTimeout(e._t);e._t=setTimeout(()=>e.style.display='none',2200)}
function md(){const o=st(),L=[],g=k=>Array.isArray(o[k])?o[k].join(', '):(o[k]||'—');
 L.push('# Insights · '+(who.value||'sin nombre')+' · '+new Date().toLocaleDateString('es-CO'),'');
 L.push('## Su operación','- Copropiedades: '+g('copropiedades'),'- Unidades: '+g('unidades'),'- Personas en el equipo: '+g('personas'),'- Zona: '+g('zona'),'- Herramientas hoy: '+g('herramientas'));
 L.push('- Horas por semana: facturación '+g('h_fact')+' · recaudo y conciliación '+g('h_conc')+' · cartera '+g('h_cart')+' · residentes y PQR '+g('h_res')+' · informes '+g('h_inf'),'- Total estimado: '+Math.round(calc())+' h/mes','- Dolor principal: '+g('dolor'),'- Usaría el tiempo en: '+g('tiempo_libre'),'');
 L.push('## El valor','- Top 3: '+g('top3'),'- Gasto hoy en herramientas: '+g('gasto_hoy'),'- Quién paga hoy: '+g('quien_paga'),'- Forma de pago preferida: '+g('forma_pago'),'- Disposición a pagar: '+g('disposicion'),'- Frenos: '+g('frenos'),'- Siguiente paso: '+g('siguiente'),'- Referidos: '+g('referidos'),'');
 const ns=o.notas||{};const ks=Object.keys(ns).filter(k=>ns[k].trim());if(ks.length){L.push('## Notas por lámina');ks.forEach(k=>L.push('- **'+k+':** '+ns[k].trim().replace(/\n+/g,' / ')))}
 return L.join('\n')}
document.getElementById('bE').onclick=()=>{const t=md();navigator.clipboard&&navigator.clipboard.writeText(t).catch(()=>{});
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/markdown'}));a.download='Insights '+(who.value||'administradora')+' '+new Date().toISOString().slice(0,10)+'.md';a.click();toast('Insights copiados y descargados')};
const dr=document.getElementById('dr');function notes(){dr.classList.toggle('on');if(dr.classList.contains('on'))nt.focus()}
document.getElementById('bN').onclick=notes;
function fs(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
document.getElementById('bF').onclick=fs;
addEventListener('keydown',e=>{const typing=/INPUT|TEXTAREA/.test(document.activeElement.tagName);
 if(e.key==='Escape'){dr.classList.remove('on');document.activeElement.blur();return}
 if(typing)return;
 if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(i+1)}
 else if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();go(i-1)}
 else if(e.key==='n'||e.key==='N'){e.preventDefault();notes()}
 else if(e.key==='f'||e.key==='F')fs()});
addEventListener('resize',fit);i=Math.max(0,(parseInt(location.hash.slice(1))||1)-1);fit();load();
'''

def s_sep(t, k, sub):
    return f'''<section class="slide dark" data-title="{k}">
<img style="position:absolute;left:64px;top:56px;width:150px" src="img/propiman-logo-white.png" alt="Propiman">
<div class="demo-t" style="font-size:72px;line-height:80px">{t}</div><div class="demo-s">{sub}</div></section>'''
QS = [("q-tamano","Su administradora"),("q-horas","Horas del equipo"),("q-gasto","Lo que paga hoy"),("q-modelo","Cómo cobrar"),
      ("q-precio","Precio por vivienda"),("q-servicios","Incluido o aparte"),("q-arranque","Arranque y compromiso"),("q-afirmaciones","Afirmaciones"),("q-cierre","Para cerrar")]
def qslides():
    out = [f'<section class="slide qs" data-key="{k}" data-title="{t}"></section>' for k,t in QS[:2]]
    out.append(s_sep("Hablemos de <em>valor</em>", "Hablemos de valor", "Unas preguntas sobre cómo tendría sentido cobrar algo así. No traemos precio: queremos entender su lógica."))
    out += [f'<section class="slide qs" data-key="{k}" data-title="{t}"></section>' for k,t in QS[2:]]
    return out

def page(slides, screen):
    body = ''.join(slides)
    extra = (f'<style>{UI_CSS}</style>' if screen else '')
    tail = (UI_HTML + f'<script>{JS}</script>') if screen else ''
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Propiman · Para administradoras</title><style>{CSS}</style>{extra}</head><body>{body}{tail}</body></html>'

def base(anim): return [s_portada(anim), s_quien(), s_herramientas(), s_red(), s_hub(anim), s_antes(), s_mock(), s_incluye(), s_arranque(), s_demo()]
pdf = base(False) + [s_cierre(11)]
VIDEO = '''<section class="slide dark" data-title="Video de la plataforma"><video class="pv" src="media/propiman-demo.mp4" poster="media/propiman-demo.jpg" playsinline preload="auto" style="position:absolute;inset:0;width:1280px;height:720px;object-fit:cover;background:#0D132D"></video><button type="button" class="vplay" aria-label="Reproducir video"><svg width="44" height="44" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z" fill="#fff"/></svg><span>Ver video</span></button></section>'''
live = base(True) + [VIDEO] + qslides() + [s_cierre(11)]
PRES = f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, nofollow">
<title>Propiman · Presentador</title><style>{CSS}</style><link rel="stylesheet" href="css/presentador.css?v=1210c"></head><body>{"".join(live)}
<div class="ui pbar"><span class="pmv-dot" id="net"></span><span id="cnt"></span><span id="pp"></span><button id="bE">Exportar respuestas</button><button id="bR">Reiniciar</button><button id="bF">Pantalla completa</button></div>
<div class="ui keym" id="key"><form id="kf"><b>Clave del presentador</b><input id="kin" type="password" autocomplete="current-password"><button>Entrar</button><small id="kmsg"></small></form></div>
<div class="ui ptoast" id="ts"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<script src="js/config.js?v=1210c"></script><script src="js/preguntas.js?v=1210c"></script><script src="js/api.js?v=1210c"></script><script src="js/presentador.js?v=1210c"></script></body></html>'''
(sp/"presentador.html").write_text(PRES, encoding="utf-8")
(sp/"_pdf.html").write_text(page(pdf, False), encoding="utf-8")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([CHROME,"--headless","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={PDF}",str(sp/"_pdf.html")],capture_output=True)
print("ok", PDF.name)

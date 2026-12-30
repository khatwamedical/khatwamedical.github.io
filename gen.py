# -*- coding: utf-8 -*-
import os, html, urllib.parse

WA = "201113103337"
BRAND = "خطوة ميديكال"
ADDR = "٨ شارع البطل أحمد عبد العزيز، عابدين، القاهرة"
HOURS = "من ٩ صباحًا حتى ١٠ مساءً، كل أيام الأسبوع"
MAIL = "khatwamedicalsolutions@gmail.com"

def wa_link(text):
    return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote(text, safe=""))

CATS = [
    ("prosthetics", "أطراف صناعية", "تفصيل حسب المقاس، تركيب ومتابعة"),
    ("orthotics", "دعامات وأجهزة تقويم", ""),
    ("wheelchairs-manual", "كراسي متحركة يدوية", ""),
    ("wheelchairs-electric", "كراسي كهربائية", ""),
    ("walking-aids", "مشايات وعكاكيز", ""),
    ("commode-chairs", "كراسي حمام", ""),
    ("medical-shoes", "أحذية طبية", ""),
    ("blood-pressure", "أجهزة ضغط", ""),
    ("glucose", "أجهزة سكر", ""),
    ("nebulisers", "أجهزة بخار", ""),
]

P = [
    # slug, name, img, category, short desc
    ("prosthetic-socket", "جراب طرف صناعي", "prosthetic-socket", "prosthetics",
     "جراب بيتفصل على مقاس الطرف، مع وصلة توصيل. المقاسات بتتاخد في العيادة أو بزيارة منزلية للقياس، والطرف بيتسلم على المقاس مع المتابعة."),
    ("prosthetic-foot", "قدم صناعي كربون", "prosthetic-foot", "prosthetics",
     "قدم صناعي من الكربون، خفيف وبيمتص الصدمة أثناء المشي. الاختيار بيتحدد حسب الوزن ومستوى النشاط."),
    ("afo", "دعامة قدم (AFO)", "afo", "orthotics",
     "دعامة كاحل وقدم بشريط لاصق قابل للضبط، بتدعم رفع القدم، وبتتلبس جوه الحذاء."),
    ("knee-brace", "دعامة ركبة طبية", "kneebrace", "orthotics",
     "دعامة ركبة بمفصلات جانبية وأربعة أحزمة لاصقة قابلة للضبط، بتدعم الركبة بعد الإصابة أو الجراحة."),
    ("wc-manual", "كرسي متحرك للنقل", "wc-manual", "wheelchairs-manual",
     "عجلات صغيرة، بيتدفع من مرافق عن طريق المقابض اللي في الضهر، ومساند ذراعين ومساند أرجل."),
    ("wc-light", "كرسي متحرك خفيف الوزن", "wc-light", "wheelchairs-manual",
     "عجلات كبيرة للدفع الذاتي، ومساند أرجل بتتطبق على الجنب للتحميل."),
    ("wc-electric", "كرسي متحرك كهربائي", "echair", "wheelchairs-electric",
     "كرسي كهربائي بعجلات كبيرة وذراع تحكم (جويستيك)، ومساند أرجل."),
    ("rollator", "مشاية بأربع عجلات", "rollator", "walking-aids",
     "مشاية بأربع عجلات وفرامل، فيها مقعد وسلة، بارتفاع قابل للضبط."),
    ("walker", "مشاية قابلة للطي", "walker", "walking-aids",
     "مشاية قابلة للطي، بارتفاع قابل للضبط، وبتتطبق للتنقل والتخزين."),
    ("crutches", "عكازان تحت الإبط", "crutches", "walking-aids",
     "عكازان تحت الإبط بارتفاع قابل للضبط ومسند إبط مبطن، وقابلين للطي."),
    ("crutches-forearm", "عكازان للذراع (كندية)", "crutches-forearm", "walking-aids",
     "عكازان للذراع بارتفاع قابل للضبط وحلقة تثبيت على الساعد."),
    ("cane", "عصا مشي", "cane", "walking-aids",
     "عصا مشي بارتفاع بيتظبط، وجسمها معدن، ومقبضها بلاستيك، وفي آخرها قطعة مطاطية."),
    ("commode", "كرسي حمام ثابت", "commode", "commode-chairs",
     "كرسي حمام بإطار معدني ومساند ذراعين مبطنة، بارتفاع قابل للضبط، ومعاه وعاء بغطاء."),
    ("commode-folding", "كرسي حمام قابل للطي", "commode-folding", "commode-chairs",
     "كرسي حمام بيتطبق للتخزين، ومساند ذراعين مبطنة، ومعاه وعاء بغطاء."),
    ("shoe-m", "حذاء طبي رياضي رجالي", "shoe-m", "medical-shoes",
     "حذاء رياضي طبي بنعل سميك ووجه شبك خفيف، بيتلبس بالرباط."),
    ("shoe-w", "حذاء طبي نسائي", "shoe-w", "medical-shoes",
     "حذاء نسائي طبي بقفل لاصق، سهل اللبس، وبنعل سميك ووجه شبك."),
    ("shoe-deep", "حذاء طبي بعمق إضافي", "shoe-deep", "medical-shoes",
     "حذاء طبي بعمق إضافي بنعل سميك، بيتلبس بالرباط."),
    ("bp-upper", "جهاز ضغط رقمي", "bp-upper", "blood-pressure",
     "جهاز ضغط رقمي بيقيس الضغط والنبض، بشاشة واضحة وزرار ذاكرة للقراءات."),
    ("bp-wrist", "جهاز ضغط رسغ", "bp-wrist", "blood-pressure",
     "جهاز ضغط بيتلبس على الرسغ، وبيقرأ الضغط والنبض ويظهرهم على الشاشة."),
    ("glucose", "جهاز قياس السكر", "glucose", "glucose",
     "جهاز قياس سكر الدم بشرائط اختبار، بيقرأ النتيجة وبيخزن القراءات."),
    ("strips", "شرائط اختبار السكر", "strips", "glucose",
     "شرائط اختبار لجهاز قياس السكر، العلبة ٧٠ شريط."),
    ("neb", "نيبولايزر منزلي", "neb", "nebulisers",
     "نيبولايزر بضاغط هواء للاستخدام المنزلي."),
    ("neb-kit", "نيبولايزر مع كوب وماسك", "neb-kit", "nebulisers",
     "نيبولايزر بضاغط هواء مع كوب وماسك بيتخزنوا جوه الجهاز، ومقبض للحمل."),
]

CSS = """
@font-face{font-family:'Cairo';src:url('assets/fonts/cairo-400.woff2') format('woff2');
  font-weight:200 900;font-style:normal;font-display:swap}
:root{
  --cream:#F7F1E6; --cream-2:#EFE6D6; --ink:#141414; --ink-soft:#4A4038;
  --orange:#F26A1B; --orange-deep:#C9510F; --white:#fff; --line:#E3D8C6;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);
  font-family:Cairo,system-ui,-apple-system,"Segoe UI",sans-serif;
  font-size:16px;line-height:1.65;overflow-wrap:break-word}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
.wrap{max-width:1080px;margin:0 auto;padding:0 18px}
.topbar{position:sticky;top:0;z-index:20;background:rgba(247,241,230,.94);
  backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.topbar .row{display:flex;align-items:center;justify-content:space-between;gap:12px;height:62px}
.topbar img{height:26px;width:auto}
.topbar .cta{display:inline-flex;align-items:center;gap:7px;background:var(--orange);
  color:#fff;font-weight:600;font-size:14px;padding:9px 14px;border-radius:999px}
.topbar .cta svg{width:17px;height:17px;flex:0 0 17px}
.hero{padding:30px 0 18px}
.hero .kicker{display:inline-block;font-size:13px;font-weight:600;color:var(--orange-deep);
  background:#fff;border:1px solid var(--line);border-radius:999px;padding:5px 12px;margin-bottom:14px}
.hero h1{font-size:34px;line-height:1.25;font-weight:800;margin:0 0 10px;letter-spacing:-.2px}
.hero p{margin:0 0 20px;color:var(--ink-soft);font-size:16px;max-width:34ch}
.btn{display:flex;align-items:center;justify-content:center;gap:9px;background:var(--orange);
  color:#fff;font-weight:700;font-size:16px;padding:14px 18px;border-radius:14px;
  box-shadow:0 6px 18px rgba(242,106,27,.22)}
.btn.ghost{background:#fff;color:var(--ink);border:1px solid var(--line);box-shadow:none}
.btn svg{width:20px;height:20px;flex:0 0 20px}
.hero-actions{display:grid;gap:10px}
.note{font-size:13px;color:var(--ink-soft);margin:12px 0 0}
.chips-wrap{position:relative;margin:0 -18px}
.chips{display:flex;gap:8px;overflow-x:auto;padding:16px 18px 8px;scrollbar-width:none;
  -webkit-overflow-scrolling:touch;scroll-snap-type:x proximity;overscroll-behavior-x:contain}
.chips::-webkit-scrollbar{display:none}
.chips a{flex:0 0 auto;background:#fff;border:1px solid var(--line);border-radius:999px;
  padding:8px 14px;font-size:13.5px;font-weight:600;white-space:nowrap;scroll-snap-align:start}
.chips-wrap::after{content:"";position:absolute;top:0;bottom:0;inset-inline-end:0;width:56px;
  pointer-events:none;border-start-end-radius:16px;border-end-end-radius:16px;
  background:linear-gradient(to left,rgba(247,241,230,0),var(--cream) 78%);
  transition:opacity .18s ease;opacity:1}
.chips-wrap.at-end::after,.chips-wrap.no-scroll::after{opacity:0}
section.cat{padding:26px 0 6px;scroll-margin-top:74px}
.cat-head{display:flex;align-items:baseline;justify-content:space-between;gap:10px;margin-bottom:14px}
.cat-head h2{font-size:21px;font-weight:800;margin:0;white-space:nowrap}
.cat-head span{font-size:12.5px;color:var(--ink-soft);text-align:left;flex:0 1 auto}
.subcount{font-size:12.5px;color:var(--ink-soft);margin:0 0 14px}
.qform{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;display:grid;gap:14px}
.qform label{display:grid;gap:7px;font-size:13.5px;font-weight:600;color:var(--ink)}
.qform input,.qform textarea{width:100%;box-sizing:border-box;font-family:inherit;font-size:15px;
  padding:12px 14px;border:1px solid var(--line);border-radius:12px;background:#FFFDF9;color:var(--ink)}
.qform input:focus,.qform textarea:focus{outline:2px solid var(--orange);outline-offset:1px;border-color:var(--orange)}
.qform textarea{min-height:110px;resize:vertical}
.qform .hint{font-size:12px;font-weight:400;color:var(--ink-soft)}
.qform button{font-family:inherit;font-size:15px;font-weight:700;border:0;border-radius:12px;
  padding:14px;background:var(--ink);color:#fff;cursor:pointer}
.qform button:disabled{opacity:.55;cursor:default}
.qmsg{margin:0;font-size:14px;line-height:1.7;border-radius:12px;padding:12px 14px;display:none}
.qmsg.ok{display:block;background:#EAF7EE;color:#1D6B34;border:1px solid #BFE3C9}
.qmsg.err{display:block;background:#FDECEA;color:#8A2B1B;border:1px solid #F3C6BE}
.qor{display:flex;align-items:center;gap:12px;margin:18px 0;color:var(--ink-soft);font-size:12.5px}
.qor::before,.qor::after{content:"";flex:1;height:1px;background:var(--line)}
.qwa{display:flex;align-items:center;justify-content:center;gap:9px;background:var(--orange);color:#fff;
  font-weight:700;font-size:15px;border-radius:12px;padding:15px;text-decoration:none}
.qwa svg{width:19px;height:19px}
.qsteps{display:grid;gap:10px;margin:0;padding:0;list-style:none}
.qsteps li{display:flex;gap:10px;font-size:14px;line-height:1.7;color:var(--ink-soft)}
.qsteps b{color:var(--ink);font-weight:600}
.qnum{flex:0 0 22px;height:22px;border-radius:50%;background:var(--orange);color:#fff;
  font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:3px}
.legal h2{font-size:18px;margin:0 0 10px}
.legal p{font-size:14px;line-height:1.85;color:var(--ink-soft);margin:0 0 10px}
.legal p:last-child{margin-bottom:0}
.legal ul{margin:0 0 10px;padding-inline-start:20px;font-size:14px;line-height:1.9;color:var(--ink-soft)}
.legal li{margin-bottom:4px}
.lgl{display:grid;gap:2px}
.lgl .row{display:flex;gap:12px;align-items:baseline;justify-content:space-between;
  border-bottom:1px dashed var(--line);padding:9px 0;font-size:14px}
.lgl .row:last-child{border-bottom:0}
.lgl .row b{font-weight:600;color:var(--ink);flex:0 0 auto}
.lgl .row span{color:var(--ink-soft);text-align:left;min-width:0;overflow-wrap:anywhere}
.lgl .row.wraprow{flex-wrap:wrap;row-gap:2px}
.lgl .row.wraprow span{flex:1 0 100%;text-align:start}
.lgl .row.wraprow a{font-size:clamp(11px,3.6vw,14px);white-space:nowrap}
.lgl .row span a{color:var(--ink);text-decoration:underline}
.todo{display:inline-block;background:#FFF3E8;border:1px dashed var(--orange);color:#8A3B0B;
  border-radius:8px;padding:3px 9px;font-size:12px;font-weight:600}
.pending{display:inline-block;background:#FFF3E8;border:1px dashed var(--orange);color:#8A3B0B;
  border-radius:8px;padding:3px 10px;font-size:12px;font-weight:700;white-space:nowrap}
.pendingnote{font-size:12.5px;line-height:1.7;color:#7A6B5C;margin:0 0 12px;background:#FFF8F1;
  border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.phead .phome{margin-inline-start:auto;color:var(--ink-soft);font-weight:600}
a.seclink{color:inherit;text-decoration:none}
.seccount{font-size:11.5px;color:#7A6B5C}
.secmore{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:6px;
  background:#F7F1E6;color:var(--ink);border:1px solid var(--line);border-radius:11px;
  padding:9px 12px;font-size:13px;font-weight:700}
.secmore svg{width:15px;height:15px;flex:0 0 15px;color:var(--orange-deep)}
.termslink{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:var(--ink-soft);
  text-decoration:underline;margin-top:10px}
footer .flinks{margin-top:10px;display:flex;flex-wrap:wrap;gap:14px;font-size:12.5px}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;
  display:flex;flex-direction:column}
.card .ph{aspect-ratio:1/1;background:#fff;display:flex;align-items:center;justify-content:center;padding:10px}
.card .ph img{width:100%;height:100%;object-fit:contain}
.card .bd{padding:10px 12px 12px;display:flex;flex-direction:column;gap:9px;flex:1}
.card h3{font-size:14.5px;line-height:1.45;font-weight:600;margin:0;min-height:42px}
.card .wa{margin-top:auto;display:flex;align-items:center;justify-content:center;gap:6px;
  background:#F7F1E6;color:var(--ink);border:1px solid var(--line);border-radius:11px;
  padding:9px 8px;font-size:13px;font-weight:700}
.card .wa svg{width:15px;height:15px}
.card .desc{font-size:12.5px;line-height:1.65;color:var(--ink-soft);margin:0}
.card .sizes{font-size:11.5px;color:#7A6B5C;margin-top:-3px}
.bhero{padding:14px 0 4px}
.bhero h1{font-size:27px;line-height:1.3;font-weight:800;margin:0 0 8px}
.bhero p{color:var(--ink-soft);font-size:15px;margin:0}

.card.wide{grid-column:1/-1;flex-direction:row;align-items:stretch}
.card.wide .ph{flex:0 0 42%;min-width:0;min-height:150px;border-inline-end:1px solid var(--line)}
.card.wide .bd{min-width:0}
.card.wide .bd{flex:1;justify-content:center}
.card.wide h3{min-height:0}
.card.wide .wa{margin-top:8px}
.build{background:#fff;border:1px solid var(--line);border-inline-start:4px solid var(--orange);
  border-radius:18px;padding:18px 20px;margin:24px 0 6px}
.build h2{font-size:19px;font-weight:800;margin:0 0 7px}
.build p{margin:0 0 14px;color:var(--ink-soft);font-size:14.5px;line-height:1.7}
.block{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px;margin:26px 0}
.block h2{font-size:20px;font-weight:800;margin:0 0 8px}
.block p{margin:0 0 14px;color:var(--ink-soft);font-size:15px}
.facts{display:grid;gap:12px;margin:0}
.fact{display:flex;gap:11px;align-items:flex-start;font-size:14.5px;color:var(--ink-soft)}
.fact span{min-width:0;overflow-wrap:anywhere}
.fact b{color:var(--ink);font-weight:700}
.dot{flex:0 0 8px;width:8px;height:8px;border-radius:50%;background:var(--orange);margin-top:9px}
footer{padding:26px 0 40px;color:var(--ink-soft);font-size:12.5px;overflow-wrap:anywhere}
footer .fbrand{display:flex;align-items:center;gap:10px;margin-bottom:12px}
footer img{height:22px;width:auto}
footer a{text-decoration:underline}
.smallprint{font-size:11.5px;line-height:1.7;color:#7A6B5C;margin-top:14px}
/* product page */
.phead{display:flex;align-items:center;gap:10px;padding:14px 0 0;font-size:13.5px;color:var(--ink-soft)}
.phead a{display:inline-flex;align-items:center;gap:6px;font-weight:600;color:var(--ink);white-space:nowrap}
.phead svg{width:16px;height:16px;flex:0 0 16px}
.pmain{padding:14px 0 0}
.pphoto{background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px;aspect-ratio:1/1;
  display:flex;align-items:center;justify-content:center}
.pphoto img{width:100%;height:100%;object-fit:contain}
.pmain h1{font-size:25px;line-height:1.35;font-weight:800;margin:18px 0 8px}
.pmain .desc{color:var(--ink-soft);font-size:15.5px;margin:0 0 16px}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
.pill{background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 12px;font-size:12.5px;font-weight:600}
.related{padding:24px 0 10px}
.related h2{font-size:18px;font-weight:800;margin:0 0 12px}
.stickywa{position:fixed;inset-inline:0;bottom:0;z-index:30;padding:10px 14px calc(10px + env(safe-area-inset-bottom));
  background:var(--cream);border-top:1px solid var(--line);box-shadow:0 -10px 22px rgba(20,20,20,.07)}
.stickywa .btn{max-width:560px;margin:0 auto}
body.has-sticky{padding-bottom:108px}
@media(min-width:700px){
  .chips{flex-wrap:wrap;overflow:visible;padding-inline:0}
  .chips-wrap{margin:0}
  .chips-wrap::after{display:none}
  .grid{grid-template-columns:repeat(3,1fr);gap:16px}
  .hero h1{font-size:44px}
  .hero-actions{grid-template-columns:auto auto;justify-content:start}
  .hero-actions .btn{padding-inline:26px}
  .card h3{font-size:15.5px}
  .pmain{display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:30px;align-items:start}
  .pmain .pphoto{grid-row:1/span 6}
  .pmain h1{margin-top:6px}
  .stickywa{position:static;background:none;padding:0;margin-top:18px}
  .stickywa .btn{max-width:none}
  body.has-sticky{padding-bottom:0}
  .build{display:grid;grid-template-columns:1fr auto;gap:8px 24px;align-items:center;padding:20px 24px}
  .build h2{grid-column:1;margin:0}
  .build p{grid-column:1;margin:0}
  .build .btn{grid-column:2;grid-row:1/span 2;white-space:nowrap;padding-inline:24px}
}
"""

WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.2-1.8-.9-2.1-1-.3-.1-.5-.2-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6.1-.1.3-.4.5-.6.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5 0-.1-.7-1.6-.9-2.2-.2-.5-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.2.2 2.1 3.3 5.2 4.5 3.1 1.2 3.5 1 4.1.9.6-.1 1.8-.7 2-1.5.2-.7.2-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/><path d="M12 2a10 10 0 0 0-8.5 15.3L2 22l4.8-1.4A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .9.9-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>'

WA_ASK = "السلام عليكم، عايز أستفسر عن: "
WA_TERMS = " — وقبل تأكيد الطلب، محتاج أعرف السعر وتكلفة التوصيل وميعاد التسليم وحق الرجوع."

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
ARROW_L = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'

def head(title, desc, extra=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#F7F1E6">
<link rel="stylesheet" href="{extra}style.css">
</head>
<body class="has-sticky">"""

def top(prefix=""):
    return f"""<header class="topbar"><div class="wrap row">
  <a href="{prefix}index.html" aria-label="{BRAND}"><img src="{prefix}assets/img/logo-1200.png" alt="{BRAND}"></a>
  <a class="cta" href="{wa_link('السلام عليكم، عايز أستفسر عن منتجات خطوة ميديكال')}" target="_blank" rel="noopener">{WA_ICON}<span>واتساب</span></a>
</div></header>"""

def foot(prefix=""):
    return f"""<footer><div class="wrap">
  <div class="fbrand"><img src="{prefix}assets/img/logo-1200.png" alt="{BRAND}"></div>
  <div>{ADDR} · واتساب 01113103337 · <a href="mailto:{MAIL}">{MAIL}</a></div>
  <div class="flinks"><a href="{prefix}quote.html">اطلب عرض سعر</a><a href="{prefix}seller.html">بيانات البائع والشروط</a></div>
  <div class="smallprint">الصور من كتالوجات الشركات المصنّعة، وممكن يختلف اللون أو التفاصيل البسيطة حسب الموديل المتوفر. الأسعار والموديلات المتاحة بتتأكد على واتساب.</div>
</div></footer>
</body></html>"""


def count_ar(n):
    if n == 1: return "منتج واحد"
    if n == 2: return "منتجان"
    if 3 <= n <= 10: return f"{n} منتجات"
    return f"{n} منتجًا"

def card(p, prefix=""):
    slug, name, img, cat, desc = p
    url = f"{prefix}products/{slug}.html"
    ask = wa_link(WA_ASK + name + WA_TERMS)
    return f"""<div class="card">
  <a class="ph" href="{url}"><img src="{prefix}assets/img/{img}.jpg" alt="{html.escape(name)}" loading="lazy"></a>
  <div class="bd"><h3><a href="{url}">{html.escape(name)}</a></h3>
  <a class="wa" href="{ask}" target="_blank" rel="noopener">{WA_ICON}<span>اطلب على واتساب</span></a></div>
</div>"""

CHIPS_JS = """<script>
(function(){
  var c=document.querySelector('.chips'); if(!c) return;
  var w=c.parentElement;
  function upd(){
    var max=c.scrollWidth-c.clientWidth;
    w.classList.toggle('no-scroll', max<=4);
    w.classList.toggle('at-end', Math.abs(c.scrollLeft)>=max-6);
  }
  c.addEventListener('scroll',upd,{passive:true});
  window.addEventListener('resize',upd);
  upd();
})();
</script>"""


def index():
    chips = "".join(f'<a href="#{c}">{html.escape(t)}</a>' for c, t, _ in CATS)
    secs = []
    for cid, title, sub in CATS:
        items = [p for p in P if p[3] == cid]
        parts = [card(p) for p in items]
        if len(parts) % 2 == 1:
            parts[-1] = parts[-1].replace('class="card"', 'class="card wide"')
        cards = "".join(parts)
        subhtml = f"<span>{html.escape(sub)}</span>" if sub else f"<span>{count_ar(len(items))}</span>"
        secs.append(f"""<section class="cat" id="{cid}">
  <div class="cat-head"><h2>{html.escape(title)}</h2>{subhtml}</div>
  <div class="grid">{cards}</div>
</section>""")
        if cid == "wheelchairs-electric":
            secs.append(f"""<section class="build" id="custom-wheelchair">
  <h2>كراسي متحركة على المقاس</h2>
  <p>الكراسي المتحركة بتتعمل على مقاس المريض وبالوزن المطلوب، والوزن بيتحدد معانا حسب حالة كل عميل. مش مقاسات جاهزة بس.</p>
  <a class="btn" href="{wa_link('السلام عليكم، عايز أستفسر عن كرسي متحرك على المقاس')}" target="_blank" rel="noopener">{WA_ICON}<span>اسأل عن كرسي على المقاس</span></a>
</section>""")
    body = f"""{top()}
<main class="wrap">
  <div class="hero">
    <span class="kicker">توريد · تركيب · صيانة</span>
    <h1>كل خطوة تفرق</h1>
    <p>أطراف صناعية وأجهزة تعويضية وكراسي متحركة وأحذية وأجهزة قياس، مع التركيب وخدمة ما بعد البيع.</p>
    <div class="hero-actions">
      <a class="btn" href="{wa_link('السلام عليكم، عايز أستفسر عن منتجات خطوة ميديكال')}" target="_blank" rel="noopener">{WA_ICON}<span>اطلب على واتساب</span></a>
      <a class="btn ghost" href="quote.html">اطلب عرض سعر</a>
      <a class="btn ghost" href="sections.html">كل الأقسام</a>
    </div>
    <p class="note">التوصيل لكل المحافظات · الطلب والاستفسار على واتساب</p>
  </div>
  <div class="chips-wrap"><nav class="chips" aria-label="الأقسام">{chips}</nav></div>
  {"".join(secs)}
  <div class="block">
    <h2>كل الأقسام</h2>
    <p>دعامات وأحزمة وأحذية وأجهزة أكتر من اللي في الصفحة دي، مقسّمة على ٩ أقسام. اختار القسم وتشوف المنتجات بمقاساتها.</p>
    <div><a class="btn" style="margin-top:4px" href="sections.html">افتح كل الأقسام</a></div>
  </div>
  <div class="block">
    <h2>زيارة منزلية لأخذ المقاسات</h2>
    <p>الأطراف الصناعية والأجهزة التعويضية بتتفصل على المقاس. بنيجي البيت لأخذ المقاسات، وبعدها التركيب والمتابعة لحد ما تمشي مرتاح.</p>
    <a class="btn" href="{wa_link('السلام عليكم، عايز أحجز زيارة منزلية لأخذ مقاسات طرف صناعي')}" target="_blank" rel="noopener">{WA_ICON}<span>احجز زيارة منزلية</span></a>
  </div>
  <div class="block">
    <h2>تواصل معانا</h2>
    <div class="facts">
      <div class="fact"><span class="dot"></span><span><b>واتساب:</b> 01113103337</span></div>
      <div class="fact"><span class="dot"></span><span><b>العنوان:</b> {ADDR}</span></div>
      <div class="fact"><span class="dot"></span><span><b>المواعيد:</b> {HOURS}</span></div>
      <div class="fact"><span class="dot"></span><span><b>الإيميل:</b> {MAIL}</span></div>
    </div>
  </div>
</main>
{foot()}"""
    page = head(f"{BRAND} — أجهزة طبية وأطراف صناعية", "خطوة ميديكال: أطراف صناعية وأجهزة تعويضية وكراسي متحركة وأحذية وأجهزة قياس، طلب واستفسار على واتساب.", "") + body
    return page.replace("</body>", CHIPS_JS + "\n</body>")

def product_page(p):
    slug, name, img, cat, desc = p
    catname = dict((c, t) for c, t, _ in CATS)[cat]
    others = [x for x in P if x[3] == cat and x[0] != slug][:4]
    rel = "".join(card(x, "../") for x in others)
    relblock = f"""<section class="related"><h2>منتجات تانية في {html.escape(catname)}</h2>
  <div class="grid">{rel}</div></section>""" if others else ""
    body = f"""{top('../')}
<main class="wrap">
  <div class="phead"><a href="../index.html#{cat}">{ARROW}<span>{html.escape(catname)}</span></a></div>
  <div class="pmain">
    <div class="pphoto"><img src="../assets/img/{img}.jpg" alt="{html.escape(name)}"></div>
    <h1>{html.escape(name)}</h1>
    <p class="desc">{html.escape(desc)}</p>
    <div class="pills"><span class="pill">متوفر جديد</span><span class="pill">توريد لكل المحافظات</span><span class="pill">خدمة ما بعد البيع</span></div>
    <div class="stickywa"><a class="btn" href="{wa_link(WA_ASK + name + WA_TERMS)}" target="_blank" rel="noopener">{WA_ICON}<span>اطلب على واتساب</span></a></div>
    <a class="termslink" href="../seller.html">السعر وتكلفة التوصيل وحق الرجوع — بيانات البائع والشروط</a>
  </div>
  {relblock}
</main>
{foot("../")}"""
    return head(f"{name} — {BRAND}", desc, "../") + body

# ---------- قسم الدعامات والأحزمة ----------
BRACES = [
    ("hard-collar", "دعامة رقبة صلبة", "move-hard-collar", "S – XL",
     "دعامة رقبة من بلاستيك طبي، والارتفاع بيتظبط بالشرائط اللاصقة على مقاس الرقبة، وبتثبت الفقرات العنقية بعد الإصابات والعمليات."),
    ("soft-collar", "دعامة رقبة طرية", "move-soft-collar", "S – 2XL",
     "دعامة رقبة من الفوم الطبي، مبطنة بالقطن من بره، وبتتلبس بالشرائط اللاصقة، للراحة وتثبيت الرقبة."),
    ("philadelphia", "دعامة فيلادلفيا", "move-philadelphia", "S – XL",
     "دعامة رقبة من جزئين، أمامي وخلفي، من الفوم الطبي، وفيها فتحة تهوية قدام، وبتستخدم بعد العمليات والحوادث وفي حالات الشد العنقي."),
    ("clavicle", "دعامة الترقوة", "move-clavicle", "S – 3XL",
     "شرائط من الفوم مغطاة بالقطن، بتتظبط في تلات اتجاهات، وبتستخدم في كسور الترقوة وتعديل وضعية الجسم."),
    ("posture", "مصحح الوقفة", "move-posture", "S – XL",
     "حزامين بيتلبسوا على الظهر، بيعملوا ضغط ودفع، والشرائط اللاصقة بتتظبط على المقاس."),
    ("posture-brace", "مصحح الوقفة بدعامة", "move-posture-brace", "S – 3XL",
     "دعامة بتغطي أعلى العمود الفقري، فيها دعامتين وشرائط على شكل X لزيادة الدعم، وخامتها بتسمح بالتهوية."),
    ("rib-belt", "حزام الضلوع", "move-rib-belt", "S – 3XL",
     "حزام مطاطي بيتلف على الصدر، بشريط لاصق أفقي، وبيستخدم في كسور الضلوع وتمزق العضلات."),
    ("abdominal-belt", "حزام البطن", "move-abdominal-belt", "S – 6XL",
     "حزام مطاطي بيتلف على البطن، بشريط لاصق أفقي، بيدعم عضلات البطن الضعيفة أو المتمزقة."),
    ("thoraco", "دعامة الظهر والصدر", "move-thoraco", "S – 4XL",
     "دعامة من خام مطاطي عالي الجودة مبطنة بالقطن، فيها ٤ دعامات معدنية في الضهر وشرائط إضافية على شكل X، و٤ دعامات قدام لدعم البطن ومنع تدرّج الحزام. لتمزق العضلات والأربطة في منطقة الظهر، ومشاكل وضعية العمود الفقري، وهشاشة العظام، وكسور الفقرات."),
    ("thoraco-normal", "دعامة الظهر والوسط نورمال", "move-thoraco-normal", "S – 4XL",
     "دعامة من خام مطاطي عالي الجودة مبطنة بالقطن، بشرائط إضافية على شكل X بتزود الدعم للفقرات، ومعاها شرائط لاصقة زيادة للتثبيت. لألم أسفل الظهر وتمزق العضلات والأربطة في منطقة الفقرات القطنية."),
    ("lumbo-gx", "دعامة الفقرات القطنية والعجزية GX", "move-lumbo-gx", "S – 5XL",
     "نفس الخامة المطاطية المبطنة بالقطن وشرائط X، وزيادة عليها ٤ دعامات معدنية في الضهر لدعم الفقرات العجزية والقطنية، و٤ دعامات قدام لدعم البطن ومنع تدرّج الحزام. لألم أسفل الظهر وتمزق العضلات والأربطة."),
    ("lumbo-normal", "دعامة الفقرات القطنية والعجزية نورمال", "move-lumbo-normal", "S – 6XL",
     "جزء خلفي من بلاستيك قوي خفيف الوزن وجيد التهوية بيثبّت منطقة الفقرات القطنية والعجزية كلها، والجزء الأمامي سهل اللبس ومقاسه بيتظبط بسهولة. بعد العمليات، وكسور الفقرات القطنية، وضيق القناة العصبية، وهشاشة العظام، وضعف العضلات المزمن، وخشونة الفقرات."),
    ("lumbo-brace", "دعامة الفقرات القطنية والعجزية بلاستيك", "move-lumbo-brace", "S – XL",
     "إطار خفيف الوزن وجيد التهوية، جزءه الخلفي بلاستيك مبطّن بالإسفنج، وبيتلف بأحزمة قابلة للتعديل للتحكم في الضغط. بيحافظ على العمود الفقري في وضعه الصحيح مع حرية الحركة. لهشاشة العظام والانزلاق الغضروفي وكسور الفقرات وبعد العمليات والحوادث وخشونة الفقرات."),
]

UPPER = [
    ("arm-sling", "شال تعليق الذراع", "move-arm-sling", "S – 2XL",
     "شال من خام متين وخفيف، فيه حلقة للإبهام بتثبت اليد، وحزام كتف بيتظبط على المقاس. بيرفع الذراع ويحافظ عليها في وضعها الطبيعي في فترة الجبس وبعد إصابات الذراع، وبيدي دعم وتثبيت للكف والذراع."),
    ("elbow-orthosis", "دعامة الكوع", "move-elbow-orthosis", "مقاس واحد",
     "دعامة من البولي إيثيلين الصلب، حافاتها مبطنة وناعمة على الجلد، وشرائطها اللاصقة بتظبط المقاس بسهولة. التصميم بيسمح بتثبيت الذراع الأول وبعدها زيادة الحركة بالتدريج حسب تعليمات الطبيب. لإصابات الكوع وتمزق العضلات والأربطة وبعد العمليات."),
    ("shoulder-support", "دعامة الكتف", "move-shoulder-support", "S – 2XL، يمين وشمال",
     "دعامة من النيوبرين عالي الجودة بتوفر الضغط والدفع اللي بيعزز الدورة الدموية، ومعاها حزام للكتف بيظبط المقاس. لخلع مفصل الكتف والإصابات الرياضية والتهاب وخشونة مفصل الكتف، وبتستخدم مع العلاج الطبيعي في برنامج إعادة التأهيل."),
    ("shoulder-abductor", "دعامة إبعاد الكتف", "move-shoulder-abductor", "مقاس واحد",
     "دعامة من فوم عالي الكثافة بتثبت الكتف على زاوية الإبعاد المناسبة لمفصل الكتف، ومعاها حزام مبطن على الكتف وحول الوسط لوضعية أفضل وأكثر راحة. لخلع مفصل الكتف وبعد عمليات الخلع."),
    ("thumb-support", "دعامة الإبهام", "move-thumb-support", "S – XL",
     "دعامة من خام مطاطي ناعم وجيد التهوية، فيها دعامة قابلة للفك بتدعم الإبهام، وشرائط لاصقة بتظبط المقاس وتعدله. لالتهاب الأوتار وتمزق الأربطة والأوتار وبعد فك الجبس."),
    ("wrist-support", "دعامة الرسغ", "move-wrist-support", "S – 3XL، يمين وشمال",
     "خام مطاطي مرن وجيد التهوية، فيها دعامة معصم قابلة للفك بتحافظ على الرسغ في وضعه الصحيح، وشرائط لاصقة قابلة للتعديل. لمتلازمة النفق الرسغي والتهاب الأوتار والالتواءات."),
    ("wrist-thumb-support", "دعامة الرسغ والإبهام", "move-wrist-thumb-support", "S – 2XL، يمين وشمال",
     "دعامتان قابلتان للفك، واحدة للإبهام وواحدة للرسغ، على خام مرن ناعم وجيد التهوية بشرائط لاصقة بتتعدل. لالتهاب الأوتار ومتلازمة دي كيرفان وإبعاد الإبهام أو التواءه وبعد الجبس."),
    ("tennis-elbow", "دعامة مرفق التنس", "move-tennis-elbow", "XS – 2XL",
     "دعامة من النيوبرين عالي الجودة بتتلف على المرفق. لالتهاب المرفق الجانبي (مرفق لاعب التنس) والأوسط (مرفق لاعب الجولف)، وللإبعاد والالتواء والتهاب الأوتار."),
    ("mallet-finger", "جبيرة صباع المطرقة", "move-mallet-finger", "قصير وطويل",
     "بتثبت الصباع المصاب وتحميه عشان يلتئم أسرع، وبتحافظ على مفاصل السلاميات في وضعها الصحيح. لهشاشة العظام وتصلب الأصابع والتواء الأصابع وكسرها."),
    ("shoulder-immobilizer", "دعامة تثبيت الكتف", "move-shoulder-immobilizer", "مقاس واحد",
     "حزام كتف مبطن ومغطى بمادة شبكية بتسمح بالتنفس، والمنتج كله من مادة ناعمة من غير بلاستيك ولا معادن حادة، وبيتظبط على المقاس، وينفع للكتف اليمين والشمال وللرجال والنساء. لإصابات وخلع مفصل الكتف."),
]

LOWER = [
    ("patella-strap", "حزام الرضفة", "move-patella-strap", "S – 2XL",
     "حزام من النيوبرين عالي الجودة وخالي من اللاتكس، بيدفع ويضغط، وتصميمه بيوزّع الضغط والدعم على الركبة كلها. بيخفف ألم الركبة الأمامية الناتج عن التهاب وتر الرضفة وليونة الغضروف."),
    ("knee-support-padded", "دعامة الركبة المبطنة", "move-knee-support-padded", "S – 4XL",
     "دعامة من النيوبرين عالي الجودة وخالي من اللاتكس، بشرائط لاصقة قابلة للتعديل وفتحة للرضفة. للالتواءات والإجهادات المتوسطة في الركبة وإصابات الركبة والتهاب المفاصل."),
    ("hinged-knee-support", "دعامة الركبة المفصلية", "move-hinged-knee-support", "S – 4XL",
     "دعامة من النيوبرين عالي الجودة، بشرائط فيلكرو قابلة للتعديل وفتحة للرضفة، وفيها مفصلات ثنائية المحور وسطية وجانبية وتعصيم ملفوف. لعدم استقرار الركبة الوسطي أو الجانبي، والخشونة، وضعف أو إصابة الأربطة، والتهاب الأوتار والمفاصل."),
    ("knee-immobilizer", "دعامة تثبيت الركبة", "move-knee-immobilizer", "أطوال ٤٠ و٥٠ و٦٠ سم",
     "مصنوعة من مادة إسفنجية ناعمة وجيدة التهوية، بأحزمة قابلة للتعديل، ودعامات معدنية وسطية وجانبية ودعامة خلفية صلبة بتثبت الركبة وتمنع انثناءها. لتثبيت الركبة بعد العمليات وفي الإصابات اللي محتاجة تثبيت كامل للساق."),
    ("knee-ranger", "دعامة الركبة رينجر", "move-knee-ranger", "S – 2XL",
     "دعامة من النيوبرين عالي الجودة بتوفر الدفع والضغط، بإغلاقات فيلكرو قابلة للتعديل ومفصلات ثنائية المحور بتحدد الحركة من ٠ لـ ١٢٠ درجة وامتداد لـ ٧٠ درجة. لتثبيت الركبة وتحديد حركة المفصل بعد جراحات الرباط الصليبي الأمامي والأربطة الجانبية والالتواء."),
    ("hinged-knee-brace", "دعامة الركبة المفصلية المفتوحة", "move-hinged-knee-brace", "مقاس واحد",
     "تصميم خفيف الوزن بفتحة قدام، ومفصلات ثنائية المحور بتسمح بحركة من ٠ لـ ١٢٠ درجة وامتداد لـ ٧٠ درجة، وأحزمة قابلة للتعديل. لإصابات الأربطة الصليبية والجانبية، وكسور الركبة، وإصابات الغضروف، وتمزق الرضفة، والتواءات الركبة."),
    ("ankle-brace", "دعامة الكاحل", "move-ankle-brace", "S – 3XL",
     "دعامة من النيوبرين عالي الجودة بتصميم على شكل ٨ حول عظمة الكعب، وفيها دعامات معدنية وسطية وجانبية بتتحكم في انقلاب الكاحل وتدعم المفصل. بتناسب الأحذية الرياضية وأحذية الشارع. لالتواءات وإجهادات الكاحل وإصابات الأنسجة."),
    ("ankle-gel-support", "دعامة الكاحل بالجل", "move-ankle-gel-support", "مقاس واحد",
     "جوانب بلاستيكية طبية وحزام كعب قابل للتعديل بيمنع الانقلاب الجانبي للكاحل، ومزوّد بجل للعلاج بالتبريد، وينفع للكاحل اليمين والشمال. لالتواء وإجهاد الكاحل، وللاستخدام الوقائي في حالة عدم استقرار الكاحل المزمن."),
    ("short-air-walker", "حذاء المشي الهوائي القصير", "move-short-air-walker", "S – 2XL",
     "طبقة خارجية من البلاستيك المصبوب وبطانة داخلية ناعمة، وحجرات هوائية قابلة للنفخ بتستوعب تغيّر الورم، ونعل داخلي مبطن، ونعل هزاز قابل للانزلاق لسهولة الحركة. لالتواءات الكاحل الحادة وما بعد الجراحة وتمزق وتر أخيل وكسور أسفل الساق والقدم والكاحل."),
    ("colored-short-air-walker", "حذاء المشي الهوائي القصير الملوّن", "move-colored-short-air-walker", "أربع ألوان",
     "نفس حذاء المشي الهوائي القصير، وبييجي بأربع ألوان."),
    ("long-air-walker", "حذاء المشي الهوائي الطويل", "move-long-air-walker", "S – 2XL",
     "طبقة خارجية من البلاستيك المصبوب وبطانة داخلية ناعمة، وحجرات هوائية قابلة للنفخ بتستوعب تغيّر الورم، ونعل داخلي مبطن ونعل هزاز. بديل أفضل للتجبير في كسور أسفل الساق والقدم والكاحل، ولالتواءات الكاحل الحادة وما بعد الجراحة وتمزق وتر أخيل."),
    ("colored-long-air-walker", "حذاء المشي الهوائي الطويل الملوّن", "move-colored-long-air-walker", "أربع ألوان",
     "نفس حذاء المشي الهوائي الطويل، وبييجي بأربع ألوان."),
    ("short-cam-walker", "حذاء المشي القصير CAM", "move-short-cam-walker", "S – 2XL",
     "نعل عريض لزيادة الثبات واستيعاب الورم أو الضمادات، بأجزاء أمامية وخلفية ووسطية وجانبية للتثبيت، ونعل مبطن بدعامات عند الكعب، وأحزمة إغلاق، ونعل هزاز لتعزيز المشي الطبيعي وتقليل الضغط. لالتواء الكاحل الحاد وما بعد الجراحة وكسور أسفل الساق والقدم والكاحل."),
    ("long-cam-walker", "حذاء المشي الطويل CAM", "move-long-cam-walker", "S – 2XL",
     "تصميم خفيف الوزن ومرن، بنعل عريض لزيادة الثبات واستيعاب الورم، وأجزاء أمامية وخلفية ووسطية وجانبية للتثبيت، ونعل مبطن بيمتص الصدمات عند الكعب، وأحزمة إغلاق ونعل هزاز. لالتواء الكاحل الحاد وكسور القدم وتمزق وتر أخيل وما بعد الجراحة وإصابات الأنسجة الرخوة وكسور الشظية."),
    ("cast-boot", "حذاء الجبس", "move-cast-boot", "S – 2XL",
     "نعل مضلع غير قابل للانزلاق، وأحزمة إغلاق علوية، والأصابع والكعب مفتوحين للراحة والتهوية. بيتلبس مع الجبس في أسفل الساق."),
]


# ---------- باقي أقسام كتالوج موف ----------
BOIL = "جلد عالي الجودة، نعل خارجي غير قابل للانزلاق، وشرائط لاصقة مريحة."
HBOIL = "جلد عالي الجودة، نعل خارجي غير قابل للانزلاق، وشرائط لاصقة مريحة، وقابل للتحميل في الكعب والبطانة."

DIABETIC = [
    ("offloading-metatarsal", "حذاء تخفيف الضغط على مشط القدم", "move-offloading-metatarsal", "XS – XL",
     "حذاء واسع بنعل بيوصل لمشط القدم، بيوزّع الضغط على القدم كلها بدل ما يتركز على المشط. لقدم السكري والقرح اللي على مشط القدم."),
    ("rocking-diabetic-shoes", "حذاء سكري هزاز", "move-rocking-diabetic-shoes", "S – XXL",
     "حذاء سكري بنعل هزاز بيسهّل المشي وبيوزّع الضغط على القدم، بشرائط لاصقة ونعل غير قابل للانزلاق."),
    ("rocking-diabetic-sandal", "صندل سكري هزاز", "move-rocking-diabetic-sandal", "S – XXL",
     "صندل سكري بنعل هزاز وشرائط لاصقة قابلة للتعديل. لقدم السكري."),
    ("diabetic-leather-gold", "حذاء سكري جلد — Leather وGold", "move-diabetic-leather-gold", "38 – 49",
     BOIL + " متوفر بخامتين: Leather وGold."),
    ("diabetic-side-velcro", "حذاء سكري بفيلكرو جانبي", "move-diabetic-side-velcro", "38 – 46",
     "جلد عالي الجودة، فيلكرو جانبي بيفتح على الجنب عشان اللبس يبقى أسهل، ونعل خارجي غير قابل للانزلاق."),
    ("diabetic-regular", "حذاء سكري عادي", "move-diabetic-regular", "30 – 50", BOIL),
    ("diabetic-sandal", "صندل سكري", "move-diabetic-sandal", "30 – 50",
     "صندل بجلد عالي الجودة ونعل خارجي غير قابل للانزلاق، بشرائط لاصقة مريحة."),
    ("diabetic-slipper", "شبشب سكري", "move-diabetic-slipper", "37 – 46",
     "شبشب بجلد عالي الجودة ونعل خارجي غير قابل للانزلاق، سهل اللبس."),
    ("diabetic-insole", "فرش سكري", "move-diabetic-insole", "38 – 46",
     "فرش طبي بيتحط جوه الحذاء، بيدعم القدم وبيوزّع الضغط. لقدم السكري."),
    ("diabetic-sports-d200", "حذاء سكري رياضي D 200", "move-diabetic-sports-d200", "36 – 41",
     "حذاء رياضي بجلد عالي الجودة، نعل خارجي غير قابل للانزلاق، وشرائط لاصقة مريحة."),
    ("orthotic-highneck-0-10", "حذاء أورثوبيدي عالي الرقبة 0-10", "move-orthotic-highneck-0-10", "36 – 42",
     "حذاء برقبة عالية بتدعم الكاحل، بجلد عالي الجودة ونعل خارجي غير قابل للانزلاق."),
    ("diabetic-d110", "حذاء سكري D 110", "move-diabetic-d110", "40 – 45", BOIL),
    ("diabetic-d10", "حذاء سكري D 10", "move-diabetic-d10", "40 – 45", BOIL),
    ("diabetic-d120", "حذاء سكري D 120", "move-diabetic-d120", "36 – 41",
     "جلد عالي الجودة بلون زيتوني وستايل سفاري، نعل خارجي غير قابل للانزلاق، وشرائط لاصقة مريحة."),
    ("diabetic-d50", "حذاء سكري D 50", "move-diabetic-d50", "36 – 41",
     "مقدمة عريضة وجزء علوي قابل للتعديل، جلد عالي الجودة، ونعل خارجي غير قابل للانزلاق."),
    ("diabetic-d60", "حذاء سكري D 60", "move-diabetic-d60", "36 – 41", BOIL),
    ("orthopedic-highneck-h10", "حذاء أورثوبيدي عالي الرقبة H 10", "move-orthopedic-highneck-h10", "39 – 45", HBOIL),
    ("diabetic-d20", "حذاء سكري D 20", "move-diabetic-d20", "39 – 45", BOIL),
    ("diabetic-d80", "حذاء سكري D 80", "move-diabetic-d80", "36 – 41", BOIL),
    ("diabetic-d90", "حذاء سكري D 90", "move-diabetic-d90", "36 – 41", BOIL),
    ("orthopedic-highneck-h20", "حذاء أورثوبيدي عالي الرقبة H 20", "move-orthopedic-highneck-h20", "39 – 45", HBOIL),
    ("diabetic-d70", "حذاء سكري D 70", "move-diabetic-d70", "39 – 45", BOIL),
    ("orthopedic-highneck-h30", "حذاء أورثوبيدي عالي الرقبة H 30", "move-orthopedic-highneck-h30", "39 – 45", HBOIL),
    ("diabetic-d30", "حذاء سكري D 30", "move-diabetic-d30", "36 – 41", BOIL),
    ("diabetic-d020", "حذاء سكري D 020", "move-diabetic-d020", "36 – 41", BOIL),
    ("diabetic-d70-short", "حذاء سكري D 70", "move-diabetic-d70-short", "33 – 38",
     "جلد عالي الجودة بلون بني، نعل خارجي غير قابل للانزلاق، وشرائط لاصقة مريحة."),
    ("diabetic-sports-d100", "حذاء سكري رياضي D 100", "move-diabetic-sports-d100", "39 – 45",
     "حذاء رياضي بجلد عالي الجودة، نعل خارجي غير قابل للانزلاق، وشرائط لاصقة مريحة."),
    ("orthopedic-highneck-h40", "حذاء أورثوبيدي عالي الرقبة H 40", "move-orthopedic-highneck-h40", "39 – 45", HBOIL),
    ("orthopedic-highneck-h50", "حذاء أورثوبيدي عالي الرقبة H 50", "move-orthopedic-highneck-h50", "39 – 45", HBOIL),
    ("orthopedic-highneck-h60", "حذاء أورثوبيدي عالي الرقبة H 60", "move-orthopedic-highneck-h60", "39 – 45",
     "جلد عالي الجودة بلون أخضر، بوت بيغطي الكاحل، نعل خارجي غير قابل للانزلاق، وقابل للتحميل في الكعب والبطانة."),
    ("heel-lift", "رفعة كعب", "move-heel-lift", "مقاس واحد",
     "رفعة كعب بتتحط جوه الحذاء لتعويض فرق الطول بين الساقين."),
]

PED_BOIL = "حذاء أطفال طبي بخام مطاطي خارجي، نعل مستقيم، ورباط تثبيت."

PEDIATRIC = [
    ("dennis-brown-sandal-splint", "صندل وجبيرة دنيس براون", "move-dennis-brown-sandal-splint", "بار 6 – 12 بوصة وصندل 14 – 24",
     "بار معدني بين الصندلين بيتظبط على مسافة محددة، والصندل من جلد طبي بشرائط. لعلاج القدم المخلبية عند الأطفال وتصحيح وضعية القدم."),
    ("bebax", "حذاء بيباكس", "move-bebax", "7.5 – 13.5",
     "حذاء بلاستيكي طبي بيتظبط على وضعية القدم بالتدريج. لعلاج القدم المخلبية في الأطفال الصغار."),
    ("talipes-shoes", "حذاء القدم المخلبية", "move-talipes-shoes", "14 – 40",
     "حذاء طبي بيتثبت على البار لتصحيح القدم المخلبية، من جلد طبي بشرائط، بمقاسات من ١٤ لـ ٤٠."),
    ("colored-talipes", "حذاء القدم المخلبية ملوّن", "move-colored-talipes", "ألوان",
     "نفس حذاء القدم المخلبية اللي بيتثبت على البار، وبييجي بأكتر من لون."),
    ("flat-foot-shoes", "حذاء القدم المسطحة", "move-flat-foot-shoes", "14 – 34",
     "حذاء طبي بيدعم قوس القدم ويثبت الكعب في وضعه، من جلد طبي، بمقاسات من ١٤ لـ ٣٤."),
    ("colored-flat-foot", "حذاء القدم المسطحة ملوّن", "move-colored-flat-foot", "ألوان",
     "نفس حذاء القدم المسطحة، وبييجي بتلات ألوان."),
    ("hip-abduction-splint", "جبيرة إبعاد الورك", "move-hip-abduction-splint", "XS – XL",
     "جبيرة بأحزمة قابلة للتعديل ودعامات جانبية، بتحافظ على مسافة الإبعاد بين الفخذين. لخلع الورك عند الأطفال وبعد العمليات."),
    ("above-knee-splint", "جبيرة فوق الركبة", "move-above-knee-splint", "على المقاس",
     "جبيرة بتتصنع على مقاس الطفل، بتثبت الفخذ والساق في وضع مستقيم."),
    ("sitting-walking-standing-hip-abduction", "جبيرة إبعاد الورك للجلوس والوقوف والمشي", "move-sitting-walking-standing-hip-abduction", "على المقاس",
     "جبيرة إبعاد الورك بتستخدم في الجلوس والوقوف والمشي، وبتتصنع على مقاس الطفل."),
    ("supra-malleolar-orthosis", "دعامة فوق الكعب", "move-supra-malleolar-orthosis", "على المقاس",
     "دعامة بتتصنع على مقاس الطفل، بتثبت الكاحل من غير ما تمنع حركة القدم."),
    ("ground-reaction-afo", "دعامة الكاحل والقدم برد فعل الأرض", "move-ground-reaction-afo", "على المقاس",
     "دعامة كاحل وقدم بتتصنع على المقاس، بتمنع سقوط القدم وبتدعم الوقوف."),
    ("corner-chair", "كرسي الزاوية", "move-corner-chair", "35 و50 و60 سم",
     "كرسي زاوية للأطفال بيثبت الطفل في وضع الجلوس الصحيح، بمقاسات ٣٥ و٥٠ و٦٠ سم."),
    ("standing-frame", "إطار الوقوف", "move-standing-frame", "75 – 150 سم",
     "إطار وقوف للأطفال بيدعم الوقوف المنتصب، بارتفاع من ٧٥ لـ ١٥٠ سم."),
    ("ankle-foot-orthosis", "دعامة الكاحل والقدم", "move-ankle-foot-orthosis", "على المقاس",
     "دعامة كاحل وقدم بلاستيكية بتتصنع على المقاس، بتثبت الكاحل والقدم في وضعها الصحيح."),
    ("pediatric-arm-sling", "شال ذراع للأطفال", "move-pediatric-arm-sling", "S – XL",
     "شال ذراع للأطفال من خام خفيف، بحلقة للإبهام وحزام كتف بيتظبط على المقاس."),
    ("pavlik-harness", "حزام بافليك", "move-pavlik-harness", "XS – L",
     "حزام بافليك بأحزمة كتف وصدر وساقين، بيثبت الفخذين في وضع الإبعاد والانثناء. لخلع الورك عند الرضع."),
    ("pediatric-p10", "حذاء أطفال P 10", "move-pediatric-p10", "23 – 32", PED_BOIL),
    ("pediatric-p20", "حذاء أطفال P 20", "move-pediatric-p20", "23 – 32", PED_BOIL),
    ("pediatric-p30", "حذاء أطفال P 30", "move-pediatric-p30", "23 – 32", PED_BOIL),
    ("pediatric-p40", "حذاء أطفال P 40", "move-pediatric-p40", "23 – 32",
     "حذاء أطفال طبي بخام مطاطي خارجي ونعل مستقيم ورباط تثبيت، بتفاصيل زيادة في التبطين والتثبيت."),
    ("pediatric-p50", "حذاء أطفال P 50", "move-pediatric-p50", "23 – 32", PED_BOIL),
    ("flat-foot-p60", "حذاء القدم المسطحة P 60", "move-flat-foot-p60", "23 – 32",
     "حذاء أطفال طبي بخام مطاطي خارجي، نعل مستقيم، ورباط تثبيت. لحالات القدم المسطحة عند الأطفال."),
    ("pediatric-p70", "حذاء أطفال P 70", "move-pediatric-p70", "23 – 32", PED_BOIL),
    ("pediatric-p80", "حذاء أطفال P 80", "move-pediatric-p80", "23 – 32", PED_BOIL),
    ("pediatric-p90", "حذاء أطفال P 90", "move-pediatric-p90", "23 – 32", PED_BOIL),
    ("talipes-sandal", "صندل القدم المخلبية", "move-talipes-sandal", "18 – 35",
     "صندل طبي بيتثبت على البار لتصحيح القدم المخلبية، بمقاسات من ١٨ لـ ٣٥."),
]

LIFESTYLE = [
    ("cervical-pad", "وسادة رقبة", "move-cervical-pad", "مقاس واحد",
     "وسادة رقبة من الفوم، بتدعم الفقرات العنقية وبتساعد على الحفاظ على انحناء الرقبة الطبيعي."),
    ("memory-foam-cervical-pillow", "مخدة رقبة ميموري فوم", "move-memory-foam-cervical-pillow", "مقاس واحد",
     "مخدة من الميموري فوم بتاخد شكل الرقبة والراس، وبتدعم الفقرات العنقية أثناء النوم."),
    ("cold-cure-cervical-pillow", "مخدة رقبة كولد كيور", "move-cold-cure-cervical-pillow", "مقاس واحد",
     "مخدة رقبة من الفوم البارد، بتدعم الفقرات العنقية وبتريّح عضلات الرقبة."),
    ("lumbar-pad", "وسادة أسفل الظهر", "move-lumbar-pad", "مقاس واحد",
     "وسادة بتتحط على الكرسي أو الكرسي المتحرك، بتدعم أسفل الظهر وبتساعد على الحفاظ على انحناءه الطبيعي."),
    ("ring-cushion", "وسادة حلقية", "move-ring-cushion", "مقاس واحد",
     "وسادة حلقية بتخفف الضغط عن منطقة العجز والمقعد، مناسبة للجلوس الطويل."),
]

SILICONE = [
    ("arch-flat-foot-insoles-adult", "فرش سيليكون لقوس القدم — كبار", "move-arch-flat-foot-insoles-adult", "S – XL",
     "فرش سيليكون بيدعم قوس القدم وبيقلل الضغط على الكعب، بيتحط جوه الحذاء."),
    ("arch-flat-foot-insoles-pediatric", "فرش سيليكون لقوس القدم — أطفال", "move-arch-flat-foot-insoles-pediatric", "XS – XL",
     "فرش سيليكون للأطفال بيدعم قوس القدم وبيقلل الضغط على الكعب، بيتحط جوه الحذاء."),
    ("full-length-silicon-insoles", "فرش سيليكون بطول القدم", "move-full-length-silicon-insoles", "S – XL",
     "فرش سيليكون بيغطي القدم كلها، بيمتص الصدمات وبيوزّع الضغط."),
    ("heel-cup", "كأس الكعب", "move-heel-cup", "S – L",
     "كأس سيليكون بيتحط تحت الكعب، بيمتص الصدمات وبيخفف ألم الكعب."),
    ("toe-separator", "فاصل أصابع", "move-toe-separator", "S – L",
     "فاصل سيليكون بين الأصابع بيمنع احتكاك الأصابع ببعضها."),
    ("metatarsal-cushion-insoles", "فرش توسيد مشط القدم", "move-metatarsal-cushion-insoles", "مقاس واحد",
     "فرش سيليكون بتوسيد عند مشط القدم، بيوزّع الضغط على المقدمة وبيخففه."),
    ("anti-varus-valgus-heel-cup", "كأس كعب مضاد للانحراف", "move-anti-varus-valgus-heel-cup", "M – 2XL",
     "كأس سيليكون بيدعم الكعب ويمنعه من الميل للداخل أو للخارج."),
    ("toe-separator-with-ring", "فاصل أصابع بحلقة", "move-toe-separator-with-ring", "مقاس واحد",
     "فاصل سيليكون بحلقة بتتلبس على الصباع، بيمنع احتكاك الأصابع ببعضها."),
    ("toe-elevator", "رافع الأصابع", "move-toe-elevator", "S – L",
     "سيليكون بيرفع الأصابع وبيخفف الضغط عن مقدم القدم."),
    ("heel-cup-lateral", "كأس كعب جانبي", "move-heel-cup-lateral", "S – L",
     "كأس سيليكون بيدعم الجانب الخارجي للكعب."),
    ("bunion-night-splint", "جبيرة ليلية لإبهام القدم", "move-bunion-night-splint", "مقاس واحد — يمين وشمال",
     "جبيرة ليلية بتثبت إبهام القدم في وضعه الصحيح أثناء النوم، من خام ناعم بشرائط لاصقة."),
    ("big-toe-protector-ring", "حامي إبهام القدم بحلقة", "move-big-toe-protector-ring", "مقاس واحد",
     "حامي سيليكون بحلقة بيحمي إبهام القدم من الاحتكاك والضغط."),
    ("tired-silicone-insole", "فرش سيليكون للقدم المتعبة", "move-tired-silicone-insole", "S – XL",
     "فرش سيليكون طري بيمتص الإجهاد عن القدم طول اليوم."),
]

ELASTIC = [
    ("above-knee-sock", "جورب ضاغط فوق الركبة", "move-above-knee-sock", "M – 3XL",
     "جورب مطاطي ضاغط بيغطي الفخذ، بيحسّن الدورة الدموية وبيقلل التورم."),
    ("above-knee-sock-silicone-band", "جورب ضاغط فوق الركبة بحزام سيليكون", "move-above-knee-sock-silicone-band", "M – 3XL",
     "نفس الجورب الضاغط فوق الركبة، وبحزام سيليكون بيمنع الجورب إنه ينزلق."),
    ("below-knee-sock", "جورب ضاغط تحت الركبة", "move-below-knee-sock", "M – 3XL",
     "جورب مطاطي ضاغط بيغطي الساق تحت الركبة، للدورة الدموية والتورم."),
    ("elastic-knee-support", "دعامة ركبة مطاطية", "move-elastic-knee-support", "M – 3XL",
     "دعامة ركبة من خام مطاطي مرن، بتوفر ضغط ودعم للركبة."),
    ("elastic-ankle-support", "دعامة كاحل مطاطية", "move-elastic-ankle-support", "M – 3XL",
     "دعامة كاحل من خام مطاطي مرن، بتضغط على المفصل وبتدعمه."),
    ("elastic-wrist-support", "دعامة رسغ مطاطية", "move-elastic-wrist-support", "M – 3XL",
     "دعامة رسغ من خام مطاطي مرن، بتدعم الرسغ وبتضغط عليه."),
]

ORTHOSES = [
    ("tibial-fracture-brace", "دعامة كسر الساق", "move-tibial-fracture-brace", "على المقاس",
     "دعامة بلاستيكية بتتصنع على مقاس المريض، بتثبت الساق بعد كسر عظمة الظنبوب بدل الجبس."),
    ("humeral-fracture-brace", "دعامة كسر عضد الذراع", "move-humeral-fracture-brace", "S – XXL",
     "دعامة بتثبت عضد الذراع بعد الكسر، بأحزمة قابلة للتعديل."),
    ("fracture-elbow-orthosis", "دعامة كسر الكوع", "move-fracture-elbow-orthosis", "مقاس واحد",
     "دعامة بتثبت مفصل الكوع بعد الكسر، بشرائط لاصقة قابلة للتعديل."),
    ("boston-brace-orthosis", "دعامة بوسطن للعمود الفقري", "move-boston-brace-orthosis", "على المقاس",
     "دعامة بوسطن بتتصنع على المقاس لعلاج انحراف العمود الفقري (الجنف)، بتمارس ضغط محسوب على الفقرات."),
    ("short-genu-recurvatum-brace", "دعامة الركبة القصيرة لمنع الرجوع للخلف", "move-short-genu-recurvatum-brace", "على المقاس",
     "دعامة قصيرة بتتصنع على المقاس، بتمنع الركبة من الرجوع للخلف."),
    ("cock-up", "دعامة رفع الرسغ", "move-cock-up", "S – 2XL، يمين وشمال",
     "دعامة بتثبت الرسغ واليد في وضع مرفوع، بشرائط لاصقة قابلة للتعديل."),
    ("swedish-afo", "دعامة الكاحل والقدم السويدية", "move-swedish-afo", "M – L، يمين وشمال",
     "دعامة كاحل وقدم من البلاستيك، بتثبت القدم وبتمنع سقوطها."),
    ("taylor-spinal-brace", "دعامة تايلور للعمود الفقري", "move-taylor-spinal-brace", "على المقاس",
     "دعامة بتتصنع على المقاس، بتدعم الفقرات الظهرية والقطنية وبتحد من حركة العمود الفقري."),
    ("total-body-support-orthosis", "دعامة دعم الجسم الكامل", "move-total-body-support-orthosis", "على المقاس",
     "دعامة بتتصنع على المقاس، بتدعم العمود الفقري من الرقبة للحوض."),
    ("knee-ankle-foot-orthosis", "دعامة الركبة والكاحل والقدم", "move-knee-ankle-foot-orthosis", "على المقاس",
     "دعامة KAFO بتتصنع على المقاس، بتدعم الركبة والكاحل والقدم في الوقوف والمشي."),
    ("hip-knee-ankle-foot-orthosis", "دعامة الورك والركبة والكاحل والقدم", "move-hip-knee-ankle-foot-orthosis", "على المقاس",
     "دعامة HKAFO بتتصنع على المقاس، بتدعم الطرف السفلي كله من الورك للقدم."),
    ("hyperextension-tlso", "دعامة الظهر والصدر TLSO", "move-hyperextension-tlso", "على المقاس",
     "دعامة TLSO بتتصنع على المقاس، بتحد من انثناء العمود الفقري للخلف وبتدعم الفقرات الظهرية."),
]


def brace_card(b):
    slug, name, img, sizes, desc = b
    ask = wa_link(WA_ASK + name + WA_TERMS)
    return f"""<div class="card">
  <div class="ph"><img src="assets/img/{img}.jpg" alt="{html.escape(name)}" loading="lazy"></div>
  <div class="bd">
    <h3>{html.escape(name)}</h3>
    <p class="desc">{html.escape(desc)}</p>
    <span class="sizes">{html.escape(sizes if sizes.startswith(("مقاس واحد", "أربع ألوان", "أطوال", "ألوان", "على المقاس")) else "المقاسات: " + sizes)}</span>
    <a class="wa" href="{ask}" target="_blank" rel="noopener">{WA_ICON}<span>اطلب على واتساب</span></a>
  </div>
</div>"""

def section_page(section, blurb, items, title, meta, h1="الدعامات والأحزمة"):
    parts = [brace_card(b) for b in items]
    if len(parts) % 2 == 1:
        parts[-1] = parts[-1].replace('class="card"', 'class="card wide"')
    cards = "".join(parts)
    if section:
        head2 = f'<div class="cat-head"><h2>{section}</h2><span>{count_ar(len(items))}</span></div>'
    else:
        head2 = f'<p class="subcount">{count_ar(len(items))}</p>'
    body = f"""{top()}
<main class="wrap">
  <div class="phead"><a href="sections.html">{ARROW}<span>كل الأقسام</span></a><a class="phome" href="index.html">الرئيسية</a></div>
  <div class="bhero">
    <h1>{h1}</h1>
    <p>{blurb}</p>
  </div>
  {head2}
  <div class="grid">{cards}</div>
  <div class="block">
    <h2>الطلب والتوصيل</h2>
    <p>بنوصّل لكل المحافظات، والطلب والاستفسار على واتساب. لو محتاج مقاس معين أو مش لاقي حاجة، ابعتلنا على واتساب وهنساعدك تختار.</p>
    <div class="facts">
      <div class="fact"><span class="dot"></span><span><b>واتساب:</b> 01113103337</span></div>
      <div class="fact"><span class="dot"></span><span><b>العنوان:</b> {ADDR}</span></div>
      <div class="fact"><span class="dot"></span><span><b>المواعيد:</b> {HOURS}</span></div>
    </div>
    <a class="termslink" href="seller.html">السعر وتكلفة التوصيل وحق الرجوع — بيانات البائع والشروط</a>
  </div>
</main>
<div class="stickywa"><a class="btn" href="{wa_link('السلام عليكم، عايز أستفسر عن دعامات وأحزمة')}" target="_blank" rel="noopener">{WA_ICON}<span>اطلب على واتساب</span></a></div>
{foot()}"""
    return head(title + " — " + BRAND, meta, "") + body

def braces_page():
    return section_page("الرقبة والظهر",
        "دعامات وأحزمة طبية للرقبة والظهر والبطن، بمقاسات مختلفة. الطلب والاستفسار على واتساب.",
        BRACES, "الدعامات والأحزمة",
        "دعامات وأحزمة طبية للرقبة والظهر والبطن من خطوة ميديكال، بمقاسات مختلفة، والطلب على واتساب.")

def upper_page():
    return section_page("الطرف العلوي",
        "دعامات وأحزمة للكتف والذراع والكوع والرسغ والإبهام، بمقاسات مختلفة. الطلب والاستفسار على واتساب.",
        UPPER, "الطرف العلوي — دعامات وأحزمة",
        "دعامات الكتف والذراع والكوع والرسغ والإبهام من خطوة ميديكال، بمقاسات مختلفة، والطلب على واتساب.")

def lower_page():
    return section_page("الطرف السفلي",
        "دعامات وأحذية طبية للركبة والكاحل والقدم، بمقاسات مختلفة. الطلب والاستفسار على واتساب.",
        LOWER, "الطرف السفلي — دعامات وأحزمة",
        "دعامات الركبة والكاحل وأحذية المشي الطبية من خطوة ميديكال، بمقاسات مختلفة، والطلب على واتساب.")


def diabetic_page():
    return section_page(None,
        "أحذية وصنادل وفرش طبية لقدم السكري، بمقاسات مختلفة. الطلب والاستفسار على واتساب.",
        DIABETIC, "أحذية السكري",
        "أحذية وصنادل وفرش طبية لقدم السكري من خطوة ميديكال، بمقاسات مختلفة، والطلب على واتساب.",
        h1="أحذية السكري")

def pediatric_page():
    return section_page(None,
        "أحذية وأجهزة وأدعامات للأطفال، وبعضها بيتصنع على المقاس. الطلب والاستفسار على واتساب.",
        PEDIATRIC, "قسم الأطفال",
        "أحذية وأجهزة وأدعامات طبية للأطفال من خطوة ميديكال، والطلب على واتساب.",
        h1="قسم الأطفال")

def lifestyle_page():
    return section_page(None,
        "وسائد ومخدات طبية للرقبة والظهر، بمقاس واحد. الطلب والاستفسار على واتساب.",
        LIFESTYLE, "الوسائد والمخدات",
        "وسائد ومخدات طبية للرقبة وأسفل الظهر من خطوة ميديكال، والطلب على واتساب.",
        h1="الوسائد والمخدات")

def silicone_page():
    return section_page(None,
        "فرش وأدوات سيليكون للقدم والأصابع، بمقاسات مختلفة. الطلب والاستفسار على واتساب.",
        SILICONE, "السيليكون",
        "فرش وأدوات سيليكون طبية للقدم من خطوة ميديكال، والطلب على واتساب.",
        h1="السيليكون")

def elastic_page():
    return section_page(None,
        "جوارب ضاغطة ودعامات مطاطية، بمقاسات مختلفة. الطلب والاستفسار على واتساب.",
        ELASTIC, "المنتجات المطاطية",
        "جوارب ضاغطة ودعامات مطاطية من خطوة ميديكال، والطلب على واتساب.",
        h1="المنتجات المطاطية")

def orthoses_page():
    return section_page(None,
        "دعامات وأجهزة تقويم، وبعضها بيتصنع على المقاس. الطلب والاستفسار على واتساب.",
        ORTHOSES, "الدعامات والأجهزة التقويمية",
        "دعامات وأجهزة تقويمية من خطوة ميديكال، والطلب على واتساب.",
        h1="الدعامات والأجهزة التقويمية")


SECTIONS = [
    ("braces.html", "الدعامات والأحزمة", "دعامات وأحزمة طبية للرقبة والظهر والبطن، بمقاسات مختلفة.", BRACES),
    ("upper-limb.html", "الطرف العلوي", "دعامات وأحزمة للكتف والذراع والكوع والرسغ والإبهام، بمقاسات مختلفة.", UPPER),
    ("lower-limb.html", "الطرف السفلي", "دعامات وأحذية طبية للركبة والكاحل والقدم، بمقاسات مختلفة.", LOWER),
    ("diabetic.html", "أحذية السكري", "أحذية وصنادل وفرش طبية لقدم السكري، بمقاسات مختلفة.", DIABETIC),
    ("pediatric.html", "قسم الأطفال", "أحذية وأجهزة وأدعامات للأطفال، وبعضها بيتصنع على المقاس.", PEDIATRIC),
    ("lifestyle.html", "الوسائد والمخدات", "وسائد ومخدات طبية للرقبة وأسفل الظهر.", LIFESTYLE),
    ("silicone.html", "السيليكون", "فرش وأدوات سيليكون للقدم والأصابع، بمقاسات مختلفة.", SILICONE),
    ("elastic.html", "المنتجات المطاطية", "جوارب ضاغطة ودعامات مطاطية، بمقاسات مختلفة.", ELASTIC),
    ("orthoses.html", "الدعامات والأجهزة التقويمية", "دعامات وأجهزة تقويم، وبعضها بيتصنع على المقاس.", ORTHOSES),
]


def sections_page():
    cards = []
    total = 0
    for href, title, blurb, items in SECTIONS:
        total += len(items)
        img = items[0][2]
        cards.append(f'''<a class="card seclink" href="{href}">
  <div class="ph"><img src="assets/img/{img}.jpg" alt="{html.escape(title)}" loading="lazy"></div>
  <div class="bd">
    <h3>{html.escape(title)}</h3>
    <p class="desc">{html.escape(blurb)}</p>
    <span class="seccount">{count_ar(len(items))}</span>
    <span class="secmore"><span>شوف القسم</span>{ARROW_L}</span>
  </div>
</a>''')
    if len(cards) % 2 == 1:
        cards[-1] = cards[-1].replace('class="card seclink"', 'class="card seclink wide"')
    body = f"""{top()}
<main class="wrap">
  <div class="phead"><a href="index.html">{ARROW}<span>الرئيسية</span></a></div>
  <div class="bhero">
    <h1>كل الأقسام</h1>
    <p>{count_ar(total)} في ٩ أقسام: دعامات وأحزمة وأحذية وأجهزة وأدوات مساعدة. اختار القسم وتشوف المنتجات بمقاساتها، والطلب والاستفسار على واتساب.</p>
  </div>
  <div class="grid">{"".join(cards)}</div>
  <div class="block">
    <h2>مش لاقي حاجة معينة؟</h2>
    <p>كلّمنا على واتساب وقول لنا محتاج إيه، ونساعدك تختار المقاس والموديل المناسب لحالتك.</p>
    <a class="btn" href="{wa_link('السلام عليكم، عايز أستفسر عن منتجات خطوة ميديكال')}" target="_blank" rel="noopener">{WA_ICON}<span>اسأل على واتساب</span></a>
    <a class="termslink" href="seller.html">السعر وتكلفة التوصيل وحق الرجوع — بيانات البائع والشروط</a>
  </div>
</main>
<div class="stickywa"><a class="btn" href="{wa_link('السلام عليكم، عايز أستفسر عن منتجات خطوة ميديكال')}" target="_blank" rel="noopener">{WA_ICON}<span>اطلب على واتساب</span></a></div>
{foot()}"""
    return head("كل الأقسام — " + BRAND,
                "أقسام خطوة ميديكال: دعامات وأحزمة، طرف علوي وسفلي، أحذية سكري، أطفال، وسائد، سيليكون، منتجات مطاطية، أجهزة تقويمية. الطلب على واتساب.") + body


TODO = '<span class="pending">بينتظر بيانات</span>'
PENDING = '<span class="pending">قيد الاستكمال</span>'


def seller_page():
    body = f"""{top()}
<main class="wrap">
  <div class="phead"><a href="index.html">{ARROW}<span>الرئيسية</span></a></div>
  <div class="bhero">
    <h1>بيانات البائع والشروط</h1>
    <p>البيانات والشروط اللي بنوضحها لك قبل ما تطلب، طبقًا لقانون حماية المستهلك رقم ١٨١ لسنة ٢٠١٨.</p>
  </div>

  <div class="block legal">
    <h2>بيانات البائع</h2>
    <p class="pendingnote">بيانات السجل التجاري والبطاقة الضريبية ومركز الصيانة لسه بتتكمل مع صاحب النشاط. بنحدّث الصفحة أول ما تتوفر.</p>
    <div class="lgl">
      <div class="row"><b>الاسم التجاري</b><span>{BRAND} للخدمات الطبية</span></div>
      <div class="row"><b>العنوان الرسمي</b><span>{ADDR}</span></div>
      <div class="row"><b>التليفون وواتساب</b><span>01113103337</span></div>
      <div class="row wraprow"><b>البريد الإلكتروني</b><span><a href="mailto:{MAIL}">{MAIL}</a></span></div>
      <div class="row"><b>رقم السجل التجاري</b><span>{PENDING}</span></div>
      <div class="row"><b>رقم البطاقة الضريبية</b><span>{PENDING}</span></div>
      <div class="row"><b>طبيعة النشاط</b><span>بيع مستلزمات وأجهزة طبية</span></div>
    </div>
  </div>

  <div class="block legal">
    <h2>المنتجات ومواصفاتها</h2>
    <p>كل منتج في الموقع ليه صفحة فيها صورته ووصفه والمقاسات المتاحة. الصور والمواصفات من كتالوجات الشركات المصنّعة، وممكن يختلف اللون أو تفصيلة بسيطة حسب الموديل المتوفر.</p>
    <p>مصدر المنتجات: شركات تصنيع مستلزمات طبية معتمدة. لو محتاج اسم المصنع أو المستورد قبل الشراء، اطلبه على واتساب وهنبعتلك بياناته.</p>
    <p>المنتجات مستلزمات وأجهزة طبية، والاستخدام بيكون حسب تعليمات الطبيب أو أخصائي التأهيل. الأجهزة اللي بتتصنع على المقاس بتتعمل بعد قياس عندنا، وبنوضح لك طريقة الاستخدام والرعاية قبل التسليم.</p>
  </div>

  <div class="block legal">
    <h2>السعر والمبالغ الإضافية</h2>
    <p>الأسعار مش معروضة على الموقع. السعر وتكلفة التوصيل وأي رسوم أو ضرائب بتتبلّغ لك على واتساب قبل تأكيد الطلب، وبنستنى موافقتك على المبلغ النهائي قبل ما نبدأ التنفيذ.</p>
    <p>مفيش أي مبلغ بيتضاف بعد كده من غير ما تعرفه وتوافق عليه.</p>
  </div>

  <div class="block legal">
    <h2>التوصيل وميعاد التسليم</h2>
    <p>بنوصّل لكل محافظات مصر. ميعاد التسليم وتكلفته بيتفق عليهم على واتساب قبل تأكيد الطلب، حسب المحافظة والمنتج.</p>
  </div>

  <div class="block legal">
    <h2>الضمان وخدمة ما بعد البيع</h2>
    <p>مدة الضمان بتختلف حسب المنتج والشركة المصنّعة، وبنبلّغك بمدة الضمان قبل تأكيد الطلب.</p>
    <p>المتابعة بعد البيع على واتساب على نفس الرقم. لو فيه أي مشكلة في المنتج، كلّمنا وهنراجعها معاك.</p>
  </div>

  <div class="block legal">
    <h2>حق الرجوع في الطلب</h2>
    <p>من حقك ترجع في الطلب خلال ١٤ يوم من استلام المنتج، من غير ما تذكر أسباب. وبنرد لك المبلغ المدفوع بنفس طريقة الدفع خلال ٧ أيام من استلامنا المنتج المرتجع.</p>
    <p>مصاريف شحن الإرجاع على العميل، إلا لو اتفقنا على غير كده أو كان المنتج فيه عيب.</p>
    <p>الحق ده مش بينطبق في الحالات اللي بيحددها القانون، ومنها:</p>
    <ul>
      <li>المنتجات اللي بتتصنع على المقاس أو بمواصفات خاصة طلبتها.</li>
      <li>المنتج اللي حالته اتغيرت بسبب الاستخدام أو سوء الحفظ.</li>
      <li>المنتجات اللي طبيعتها أو تغليفها بيمنع إرجاعها لحالتها الأصلية.</li>
    </ul>
  </div>

  <div class="block legal">
    <h2>الصيانة</h2>
    <div class="lgl">
      <div class="row"><b>مركز الصيانة</b><span>{PENDING}</span></div>
      <div class="row"><b>طريقة الصيانة</b><span>كلّمنا على واتساب وبنوضح لك خطوات الصيانة أو الاستبدال.</span></div>
    </div>
  </div>

  <div class="block legal">
    <h2>تأكيد الطلب وبياناته</h2>
    <p>الطلب بيتم على واتساب. بعد تأكيدك بنبعت لك رسالة فيها المنتج والسعر وتكلفة التوصيل وميعاد التسليم وبيانات البائع، وبيفضل عندك محفوظ.</p>
    <p>لو حابب تعدّل الطلب أو تلغيه، كلّمنا على واتساب في أي وقت قبل التسليم.</p>
  </div>

  <div class="block">
    <h2>عايز تسأل عن حاجة؟</h2>
    <p>كلّمنا على واتساب وهنرد عليك بنفس اليوم.</p>
    <div class="facts">
      <div class="fact"><span class="dot"></span><span><b>واتساب:</b> 01113103337</span></div>
      <div class="fact"><span class="dot"></span><span><b>المواعيد:</b> {HOURS}</span></div>
    </div>
    <div><a class="btn" style="margin-top:16px" href="{wa_link('السلام عليكم، عندي استفسار عن بيانات البائع والشروط')}" target="_blank" rel="noopener">{WA_ICON}<span>اسأل على واتساب</span></a></div>
  </div>
</main>
{foot()}"""
    return head("بيانات البائع والشروط — " + BRAND,
                "بيانات البائع وشروط البيع والتوصيل وحق الرجوع في خطوة ميديكال، طبقًا لقانون حماية المستهلك ١٨١ لسنة ٢٠١٨.") + body


Q_JS = """<script>
(function(){
  var f=document.getElementById('qform');
  if(!f) return;
  var msg=document.getElementById('qmsg');
  function val(id){var e=document.getElementById(id);return e?e.value.trim():''}
  function show(kind,text){msg.className='qmsg '+kind;msg.textContent=text}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var name=val('qname'),phone=val('qphone'),need=val('qneed'),city=val('qcity');
    if(!name||!phone||!need){show('err','لازم تكتب الاسم والموبايل واللي محتاجه.');return}
    var t='السلام عليكم، عايز عرض سعر.\\nالاسم: '+name+'\\nالموبايل: '+phone+'\\nالمطلوب: '+need+(city?'\\nالمحافظة: '+city:'');
    window.open('https://wa.me/201113103337?text='+encodeURIComponent(t),'_blank');
    show('ok','فتحنا لك واتساب بالبيانات جاهزة — دوس إرسال وهنرد عليك في نفس اليوم.');
  });
})();
</script>"""


def quote_page():
    wa = wa_link('السلام عليكم، عايز عرض سعر.')
    body = f"""{top()}
<main class="wrap">
  <div class="phead"><a href="index.html">{ARROW}<span>الرئيسية</span></a></div>
  <div class="bhero">
    <h1>اطلب عرض سعر</h1>
    <p>اكتب اسمك ورقمك واللي محتاجه بكلامك، وهنرد عليك بالسعر والتفاصيل على واتساب.</p>
  </div>

  <form class="qform" id="qform" novalidate>
    <label>الاسم
      <input id="qname" name="name" type="text" autocomplete="name" placeholder="اسمك">
    </label>
    <label>الموبايل
      <input id="qphone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="01xxxxxxxxx">
    </label>
    <label>محتاج إيه؟
      <span class="hint">اكتب الجهاز أو المنتج اللي بتدور عليه، أو المشكلة اللي محتاج حل لها.</span>
      <textarea id="qneed" name="need" placeholder="مثال: محتاج كرسي متحرك لوالدي، ووزنه تقريبًا ٩٠ كيلو"></textarea>
    </label>
    <label>المحافظة <span class="hint">(اختياري)</span>
      <input id="qcity" name="city" type="text" autocomplete="address-level1" placeholder="القاهرة">
    </label>
    <button id="qsend" type="submit">ابعت الطلب</button>
    <p class="qmsg" id="qmsg"></p>
  </form>

  <div class="qor">أو</div>
  <a class="qwa" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>كلّمنا على واتساب</span></a>

  <div class="block">
    <h2>الطلب بيمشي إزاي</h2>
    <ul class="qsteps">
      <li><span class="qnum">١</span><span><b>تبعت الطلب</b> بالاسم والرقم واللي محتاجه.</span></li>
      <li><span class="qnum">٢</span><span><b>بنكلمك على واتساب</b> ناسألك على التفاصيل اللي تناسب حالتك.</span></li>
      <li><span class="qnum">٣</span><span><b>بنبعت لك عرض السعر</b> وتكلفة التوصيل وميعاده قبل أي تأكيد.</span></li>
    </ul>
    <p style="font-size:13px;color:var(--ink-soft);margin:14px 0 0">السعر وتكلفة التوصيل وميعاد التسليم بيتفق عليهم على واتساب قبل تأكيد الطلب. <a href="seller.html" style="color:var(--ink);text-decoration:underline">بيانات البائع والشروط</a></p>
  </div>

  <div class="block">
    <h2>عايز تسأل بسرعة؟</h2>
    <p>الواتساب أسرع، وهنرد عليك في نفس اليوم.</p>
    <div class="facts">
      <div class="fact"><span class="dot"></span><span><b>واتساب:</b> 01113103337</span></div>
      <div class="fact"><span class="dot"></span><span><b>المواعيد:</b> {HOURS}</span></div>
    </div>
  </div>
</main>
<div class="stickywa"><a class="btn" href="{wa}" target="_blank" rel="noopener">{WA_ICON}<span>كلّمنا على واتساب</span></a></div>
{foot()}"""
    page = head("اطلب عرض سعر — " + BRAND,
                "ابعت طلب عرض سعر لخطوة ميديكال: اكتب اللي محتاجه ورقمك، وهنرد عليك على واتساب بالسعر والتفاصيل.") + body
    return page.replace("</body>", Q_JS + "\n</body>")


if __name__ == "__main__":
    open("style.css", "w", encoding="utf-8").write(CSS)
    open("index.html", "w", encoding="utf-8").write(index())
    open("seller.html", "w", encoding="utf-8").write(seller_page())
    open("quote.html", "w", encoding="utf-8").write(quote_page())
    open("braces.html", "w", encoding="utf-8").write(braces_page())
    open("upper-limb.html", "w", encoding="utf-8").write(upper_page())
    open("lower-limb.html", "w", encoding="utf-8").write(lower_page())
    open("diabetic.html", "w", encoding="utf-8").write(diabetic_page())
    open("pediatric.html", "w", encoding="utf-8").write(pediatric_page())
    open("lifestyle.html", "w", encoding="utf-8").write(lifestyle_page())
    open("silicone.html", "w", encoding="utf-8").write(silicone_page())
    open("elastic.html", "w", encoding="utf-8").write(elastic_page())
    open("orthoses.html", "w", encoding="utf-8").write(orthoses_page())
    open("sections.html", "w", encoding="utf-8").write(sections_page())
    os.makedirs("products", exist_ok=True)
    for p in P:
        open(f"products/{p[0]}.html", "w", encoding="utf-8").write(product_page(p))
    print("pages:", 9 + len(P), "products:", len(P), "sections:", len(BRACES)+len(UPPER)+len(LOWER)+len(DIABETIC)+len(PEDIATRIC)+len(LIFESTYLE)+len(SILICONE)+len(ELASTIC)+len(ORTHOSES))

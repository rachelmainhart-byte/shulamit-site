# בונה את דפי האתר מהטקסטים שבקובץ הזה. מריצים: python3 tools/build_pages.py
# הגלריה, ההמלצות, הקליניקות, השובר ופרטי הקשר נטענים בזמן אמת מ-content/ (עמוד הניהול).
import os, urllib.parse, html, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://rachelmainhart-byte.github.io/shulamit-site/'
PHONE = '972533966277'

def ver(name):
    # גרסה לפי תוכן הקובץ, כדי שהטלפון לא יציג עיצוב ישן מהזיכרון
    return hashlib.md5(open(os.path.join(ROOT, name), 'rb').read()).hexdigest()[:8]


def wa(msg):
    return f'https://wa.me/{PHONE}?text=' + urllib.parse.quote(msg)

def e(s):
    return html.escape(s, quote=True)

NAV = [('index.html#treatments', 'הטיפולים'), ('brows.html', 'גבות בשיטת פודרה'), ('lips.html', 'פיגמנט שפתיים'),
       ('lashline.html', 'קו ריסים'), ('removal.html', 'הסרת איפור קבוע'), ('makeup.html', 'איפור כלות וערב'),
       ('shaping.html', 'עיצוב ושיקום גבות'), ('lift.html', 'הרמת גבות וריסים'),
       ('gallery.html', 'לפני ואחרי'), ('about.html', 'על שולמית'), ('index.html#gift', 'שובר מתנה'),
       ('index.html#clinics', 'הקליניקות'), ('#contact', 'יצירת קשר')]

WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.3 19.4L3 29l6.8-1.7A13 13 0 1 0 16 3Zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-4 1 1-3.9-.3-.4A10.6 10.6 0 1 1 16 26.6Zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.6-.4Z"/></svg>'

ORN = '<span class="orn" aria-hidden="true"><img src="images/brand/lotus-orn.png" alt="" width="55" height="40"></span>'

def head(title, desc, page, search):
    url = BASE + ('' if page == 'index.html' else page)
    return f'''<!DOCTYPE html>
<html dir="rtl" lang="he">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="he_IL">
<meta property="og:site_name" content="שולמית אפרהימי">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}images/og-2.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="הלוגו של שולמית: לוטוס עם פרופיל של אישה והכיתוב SHULAMIT Beauty Clinic">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{BASE}images/og-2.jpg">
<link rel="icon" type="image/png" sizes="32x32" href="images/brand/icon-32.png">
<link rel="apple-touch-icon" href="images/brand/icon-180.png">
<link rel="canonical" href="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600&family=Bellefair&family=Heebo:wght@300;400;500&display=swap">
<link rel="stylesheet" href="styles.css?v={ver('styles.css')}">
</head>
'''

def header(page):
    cur = ' aria-current="page"'
    links = '\n'.join(f'    <a href="{h}"{cur if h == page else ""}>{t}</a>' for h, t in NAV)
    return f'''<body data-page="{page}">

<div class="draft" id="draft-banner" hidden>תצוגה מקדימה: חלק מהטקסטים והתמונות לדוגמה</div>

<header class="hdr">
  <button class="menu-btn" id="menu-btn" aria-label="תפריט" aria-expanded="false" aria-controls="nav"><i></i><i></i><i></i></button>
  <a class="logo" href="index.html" aria-label="שולמית, לדף הבית">
    <img src="images/brand/logo-gold-2.png" alt="SHULAMIT Beauty Clinic" width="480" height="269">
  </a>
  <a class="hdr-wa wa-link" href="{wa('היי שולמית, הגעתי מהאתר ואשמח לשמוע פרטים על איפור קבוע')}" target="_blank" rel="noopener" aria-label="וואטסאפ">{WA_ICON}</a>
  <nav id="nav" class="nav" hidden>
{links}
  </nav>
</header>

<main id="top">
'''

def contact_block(msg, bg='cream'):
    return f'''
<section class="sec {bg}" id="contact">
  <div class="wrap narrow">
    <div class="st">{ORN}<h2>יצירת קשר</h2><p>הכי מהיר בוואטסאפ</p></div>
    <a class="btn big wa-link" href="{wa(msg)}" data-wa-msg="{e(msg)}" target="_blank" rel="noopener">לשליחת הודעה בוואטסאפ</a>
    <dl class="contact" id="contact-list"><dt>וואטסאפ וטלפון</dt><dd><a href="{wa(msg)}" dir="ltr">053-396-6277</a></dd><dt>מייל</dt><dd><a href="mailto:shulamit.efr@gmail.com">shulamit.efr@gmail.com</a></dd><dt>קליניקות</dt><dd>צפת ופתח תקווה</dd></dl>
  </div>
</section>
'''

def footer(msg):
    return f'''</main>

<footer class="foot">
  <div class="logo foot-logo">
    <img src="images/brand/logo-gold-2.png" alt="SHULAMIT Beauty Clinic" width="480" height="269">
  </div>
  <nav class="foot-nav" aria-label="ניווט בתחתית">
    <a href="brows.html">גבות</a><a href="lips.html">שפתיים</a><a href="lashline.html">קו ריסים</a><a href="removal.html">הסרה</a><a href="makeup.html">כלות וערב</a><a href="shaping.html">עיצוב גבות</a><a href="lift.html">הרמת גבות וריסים</a><a href="gallery.html">לפני ואחרי</a><a href="about.html">על שולמית</a>
  </nav>
  <p>שולמית אפרהימי · איפור קבוע · צפת ופתח תקווה</p>
  <p class="small">© <span id="year"></span></p>
</footer>

<a class="wa-float wa-link" href="{wa(msg)}" data-wa-msg="{e(msg)}" target="_blank" rel="noopener" aria-label="וואטסאפ לשולמית">
  {WA_ICON}
</a>

<dialog class="lightbox" id="lightbox">
  <button class="lb-close" id="lb-close" aria-label="סגירה">×</button>
  <div id="lb-body"></div>
</dialog>

<script src="script.js?v={ver('script.js')}"></script>
</body>
</html>
'''

def sample(text='טקסט לדוגמה'):
    return f'<p class="sample">{text}</p>'

def todo(text='יתווסף'):
    return f'<span class="todo">{text}</span>'

# ---------- דף טיפול ----------
STEPS_INTRO = 'הטיפול מתבצע בשני טיפולים: טיפול עיקרי שנותן כ-80% מהתוצאה, ואחרי כחודש וחצי טיפול שני משלים, כדי שתהיה תוצאה מושלמת ועמידה.'

def steps(area):
    return f'''    <ol class="steps">
      <li><h4>שיחת ייעוץ</h4><p>דבר ראשון, שיחה או פגישת ייעוץ, כדי להבין באמת מה מפריע לך, מה הצורך שלך ומה את רוצה. תיאום ציפיות.</p></li>
      <li><h4>שרטוט מדויק</h4><p>לפני תחילת העבודה אני משרטטת לך את {area} בצורה מדויקת וסימטרית, כך שכבר תוכלי לראות איך תהיה התוצאה.</p></li>
      <li><h4>הטיפול העיקרי</h4><p>הטיפול העיקרי נותן כ-80% מהתוצאה.</p></li>
      <li><h4>טיפול שני, כחודש וחצי אחרי</h4><p>טיפול משלים, כדי שתהיה תוצאה מושלמת ועמידה.</p></li>
    </ol>'''

def faq(items):
    out = []
    for q, a in items:
        body = f'<p>{a}</p>' if a else f'<p class="todo">התשובה תיכתב לפי שולמית</p>'
        out.append(f'      <details><summary>{q}</summary>{body}</details>')
    return '\n'.join(out)

def treatment_page(p):
    msg = p['wa']
    goals = ''.join(f'<li>{g}</li>' for g in p['goals']) if p['goals'] else ''
    goals_html = f'<ul class="ticks big">{goals}</ul>' if goals else f'<p>{todo("יתווסף לפי שולמית")}</p>'
    process = ''
    if p.get('process', True):
        process = f'''
<section class="sec blush" id="process">
  <div class="wrap narrow">
    <div class="st">{ORN}<h2>שלבי העבודה</h2><p>{STEPS_INTRO}</p></div>
{steps(p['area'])}
  </div>
</section>
'''
    healing = ''.join(f'<li>{h}</li>' for h in p['healing'])
    healing_html = f'<ul class="ticks big">{healing}</ul>' if healing else f'<p>{todo("יתווסף לפי שולמית")}</p>'
    after = ''.join(f'<li>{h}</li>' for h in p['aftercare'])
    after_html = f'<ul class="ticks big">{after}<li class="todo">שאר ההוראות, יום אחרי יום: יתווספו לפי שולמית</li></ul>'
    return head(p['title'] + ' · שולמית אפרהימי', p['desc'], p['page'], p['search']) + header(p['page']) + f'''
<section class="page-hero">
  <div class="wrap page-hero-in">
    <div>
      <p class="crumb"><a href="index.html">דף הבית</a> › <a href="index.html#treatments">הטיפולים</a></p>
      <h1>{p['title']}</h1>
      <p class="lead">{p['lead']}</p>
      {sample() if p.get('lead_sample') else ''}
      <a class="btn wa-link" href="{wa(msg)}" data-wa-msg="{e(msg)}" target="_blank" rel="noopener">לתיאום תור</a>
    </div>
    <figure class="hero-ba" id="hero-ba" data-treatment="{p['key']}"></figure>
  </div>
</section>

<section class="sec cream" id="goals">
  <div class="wrap narrow">
    <div class="st">{ORN}<h2>{p['goals_title']}</h2></div>
    {goals_html}
  </div>
</section>
{process}
<section class="sec cream" id="gallery">
  <div class="wrap">
    <div class="st">{ORN}<h2>לפני ואחרי</h2><p>{p['gallery_sub']}</p></div>
    <div class="grid" id="grid" data-treatment="{p['key']}"></div>
    {f'<p class="note">{p["gallery_note"]}</p>' if p.get('gallery_note') else ''}
    <p class="sample" id="gallery-sample" hidden>תמונות לדוגמה</p>
    <p class="more"><a href="gallery.html">לכל הגלריה</a></p>
  </div>
</section>

<section class="sec blush" id="healing">
  <div class="wrap narrow">
    <div class="st">{ORN}<h2>ההחלמה</h2></div>
    {healing_html}
  </div>
</section>

<section class="sec cream" id="aftercare">
  <div class="wrap narrow">
    <div class="st">{ORN}<h2>הוראות אחרי הטיפול</h2><p>אפשר לשמור את הדף הזה ולחזור אליו</p></div>
    {after_html}
  </div>
</section>

<section class="sec blush" id="faq">
  <div class="wrap narrow">
    <div class="st">{ORN}<h2>שאלות נפוצות</h2></div>
    <div class="faq">
{faq(p['faq'])}
    </div>
  </div>
</section>
''' + contact_block(msg) + footer(msg)

COMMON_FAQ = [('זה כואב?', ''), ('כמה זמן זה מחזיק?', ''), ('למי הטיפול לא מתאים?', '')]
PEEL = ['בשבוע הראשון האזור מתייבש ומתקלף. זה חלק רגיל מההחלמה.', 'לא מקלפים ולא מגרדים: נותנים לקילוף לרדת לבד.']
LIPS_HEAL = 'הנפיחות יורדת לחלוטין תוך כמה שעות, ובמהלך ההחלמה הפיגמנט מתבהר בכ-40% לתוצאה טבעית, עדינה ומושלמת.'

PAGES = [
  dict(key='brows', page='brows.html', title='גבות בשיטת פודרה', area='הגבות',
       desc='איפור קבוע בגבות בשיטת פודרה אצל שולמית אפרהימי: שרטוט מדויק, מילוי חוסרים ותיקון אסימטריה. צפת ופתח תקווה.',
       search='Page about powder brows permanent makeup treatment: goals, work stages, before and after gallery, healing, aftercare, questions and WhatsApp booking.',
       lead='גבות מלאות, רכות ומדויקות, שמותאמות לפנים שלך.', lead_sample=True,
       goals_title='המטרות של איפור קבוע בגבות',
       goals=['מילוי אזורים דלילים וחוסרים בשיער', 'יצירת מראה של גבות מלאות ועשירות', 'שיפור צורת הגבות והמסגרת שהן מעניקות לפנים',
              'שיקום מראה של גבות שהידלדלו או איבדו את צורתן עם השנים', 'תיקון חוסר סימטריה בין הגבות'],
       gallery_sub='תוצאות אחרי החלמה', healing=PEEL + ['במשך כמה שבועות הפיגמנט מתייצב ומגיע לגוון הסופי.'], aftercare=PEEL[1:],
       faq=[('מתי רואים את התוצאה הסופית?', 'אחרי שבוע של קילוף, ועוד כמה שבועות עד שהפיגמנט מתייצב. הטיפול השני, כחודש וחצי אחרי הראשון, משלים את התוצאה.')] + COMMON_FAQ,
       wa='היי שולמית, אשמח לשמוע על איפור קבוע בגבות'),
  dict(key='lips', page='lips.html', title='פיגמנט שפתיים', area='השפתיים',
       desc='פיגמנט שפתיים אצל שולמית אפרהימי: שפתיים מלאות ואחידות יותר, בגוון רענן וטבעי. צפת ופתח תקווה.',
       search='Page about lip pigmentation (lip blush) permanent makeup: goals, work stages, gallery, healing with swelling and lightening, aftercare, questions, WhatsApp booking.',
       lead='צבע עדין שמגדיר את קו השפתיים ומחזיר להן גוון, בגוון שבוחרות יחד.', lead_sample=True,
       goals_title='המטרות של פיגמנט שפתיים',
       goals=['יצירת מראה שפתיים מלא ואחיד יותר', 'רענון גוון השפתיים', 'שיפור מראה של שפתיים שאיבדו את הפיגמנט הטבעי שלהן', 'יצירת איזון והרמוניה בין שני צדי הפנים'],
       gallery_sub='רוב התמונות אחרי החלמה. תמונה מיד אחרי הטיפול מסומנת.',
       gallery_note='אחרי טיפול שפתיים הנפיחות יורדת לחלוטין תוך כמה שעות, ובמהלך ההחלמה הפיגמנט מתבהר בכ-40%. לכן תמונה שצולמה מיד אחרי הטיפול נראית אחרת מהתוצאה הסופית.',
       healing=[LIPS_HEAL] + PEEL, aftercare=PEEL[1:],
       faq=[('למה השפתיים נראות אחרת מיד אחרי הטיפול?', LIPS_HEAL)] + COMMON_FAQ,
       wa='היי שולמית, אשמח לשמוע על פיגמנט שפתיים'),
  dict(key='lashline', page='lashline.html', title='קו ריסים', area='קו הריסים',
       desc='איפור קבוע בקו הריסים אצל שולמית אפרהימי: הדגשת קו הריסים ומסגרת מודגשת לעיניים. צפת ופתח תקווה.',
       search='Page about lash line enhancement permanent makeup: goals, work stages, gallery, healing, aftercare, questions, WhatsApp booking.',
       lead='קו דק בבסיס הריסים שמעבה את המבט, בלי לצייר אייליינר כל יום.', lead_sample=True,
       goals_title='המטרות של קו ריסים',
       goals=['הדגשת קו הריסים', 'הענקת מסגרת מודגשת לעיניים', 'פחות התעסקות באיפור בכל בוקר'],
       gallery_sub='תוצאות אחרי החלמה', healing=[], aftercare=[],
       faq=COMMON_FAQ, wa='היי שולמית, אשמח לשמוע על איפור קבוע בקו הריסים'),
  dict(key='removal', page='removal.html', title='הסרת איפור קבוע', area='האזור',
       desc='הסרה ותיקון של איפור קבוע ישן שהכחיל, דהה או לא יצא טוב, אצל שולמית אפרהימי.',
       search='Page about removing old permanent makeup that turned blue or faded: what it fixes, gallery of removals, process, questions, WhatsApp contact.',
       lead='איפור קבוע שנעשה פעם ועם השנים הכחיל, דהה או פשוט לא מתאים לפנים? אפשר להסיר ולתקן, ולהתחיל מחדש.', lead_sample=True,
       goals_title='מה אפשר לתקן', goals=['גוון שהכחיל או השתנה', 'צבע שדהה בצורה לא אחידה', 'צורה שלא מתאימה לפנים'],
       process=False, gallery_sub='לפני ואחרי של הסרות', healing=[], aftercare=[],
       faq=[('באיזו שיטה מסירים?', ''), ('כמה מפגשים צריך?', ''), ('אפשר לעשות איפור קבוע חדש אחרי ההסרה?', '')],
       wa='היי שולמית, יש לי איפור קבוע ישן ואשמח לשמוע על הסרה'),
]

OTHER = [
  dict(key='makeup', page='makeup.html', title='איפור כלות וערב',
       desc='איפור כלות ואיפור ערב לאירועים אצל שולמית אפרהימי.',
       search='Page about bridal and evening makeup for events, with a gallery and WhatsApp booking.',
       lead='מלבד איפור קבוע, שולמית מאפרת כלות ונשים לאירועים: איפור שמחמיא לפנים, מחזיק לאורך הערב ונראה טוב גם בתמונות.',
       info=['מה כלול באיפור', 'ניסיון איפור לפני החתונה', 'הגעה למקום האירוע'],
       btn='לתיאום תור', wa='היי שולמית, אשמח לשמוע על איפור לאירוע'),
  dict(key='shaping', page='shaping.html', title='עיצוב ושיקום גבות',
       desc='עיצוב גבות בצורה שמתאימה לפנים, ושיקום גבות, אצל שולמית אפרהימי. צפת ופתח תקווה.',
       search='Page about brow shaping and brow restoration (not permanent makeup): what it is, gallery, what to know, WhatsApp booking.',
       lead='עיצוב גבות בצורה שמתאימה לפנים שלך, וטיפול בגבות שצריכות שיקום, בלי איפור קבוע.',
       info=['מה כולל הטיפול', 'כמה זמן הוא מחזיק', 'כל כמה זמן כדאי לחזור'],
       btn='לתיאום תור', wa='היי שולמית, אשמח לשמוע על עיצוב ושיקום גבות'),
  dict(key='lift', page='lift.html', title='הרמת גבות וריסים',
       desc='הרמת גבות והרמת ריסים אצל שולמית אפרהימי: מבט פתוח ומסודר. צפת ופתח תקווה.',
       search='Page about brow lift and lash lift treatments: what they are, gallery, what to know, WhatsApp booking.',
       lead='הרמה וסידור של שערות הגבות והריסים, למבט פתוח ומסודר יותר.',
       info=['כמה זמן התוצאה מחזיקה', 'מה לא עושים ביממה הראשונה', 'למי הטיפול לא מתאים'],
       btn='לתיאום תור', wa='היי שולמית, אשמח לשמוע על הרמת גבות וריסים'),
]

def other_page(p):
    msg = p['wa']
    info = ''.join(f'<li>{t}: {todo()}</li>' for t in p['info'])
    return head(p['title'] + ' · שולמית אפרהימי', p['desc'], p['page'], p['search']) + header(p['page']) + f'''
<section class="page-hero">
  <div class="wrap page-hero-in">
    <div>
      <p class="crumb"><a href="index.html">דף הבית</a> › <a href="index.html#treatments">הטיפולים</a></p>
      <h1>{p['title']}</h1>
      <p class="lead">{p['lead']}</p>
      {sample()}
      <a class="btn wa-link" href="{wa(msg)}" data-wa-msg="{e(msg)}" target="_blank" rel="noopener">{p['btn']}</a>
    </div>
    <figure class="hero-ba" id="hero-ba" data-treatment="{p['key']}" data-fallback="images/samples/{p['key']}.svg"></figure>
  </div>
</section>
<section class="sec cream" id="gallery">
  <div class="wrap">
    <div class="st">{ORN}<h2>עבודות</h2></div>
    <div class="grid" id="grid" data-treatment="{p['key']}"></div>
    <p class="sample" id="gallery-sample" hidden>תמונות לדוגמה</p>
  </div>
</section>
<section class="sec blush" id="info">
  <div class="wrap narrow">
    <div class="st">{ORN}<h2>מה חשוב לדעת</h2></div>
    <ul class="ticks big">{info}</ul>
  </div>
</section>
''' + contact_block(msg) + footer(msg)

def gallery_page():
    msg = 'היי שולמית, ראיתי את הגלריה באתר ואשמח לשמוע פרטים'
    return head('לפני ואחרי · שולמית אפרהימי', 'גלריית לפני ואחרי של שולמית אפרהימי: גבות, שפתיים, קו ריסים, הסרה ואיפור כלות.', 'gallery.html',
                'Before and after gallery of permanent makeup results, filterable by treatment.') + header('gallery.html') + f'''
<section class="sec cream" id="gallery">
  <div class="wrap">
    <div class="st">{ORN}<h1 class="h2">לפני ואחרי</h1><p>רוב התמונות צולמו אחרי החלמה. תמונה שצולמה מיד אחרי הטיפול מסומנת.</p></div>
    <div class="chips" id="chips" role="group" aria-label="סינון לפי טיפול"></div>
    <div class="grid" id="grid"></div>
    <p class="note">אחרי טיפול שפתיים הנפיחות יורדת לחלוטין תוך כמה שעות, ובמהלך ההחלמה הפיגמנט מתבהר בכ-40%. לכן תמונה שצולמה מיד אחרי הטיפול נראית אחרת מהתוצאה הסופית.</p>
    <p class="sample" id="gallery-sample" hidden>תמונות לדוגמה</p>
  </div>
</section>
''' + contact_block(msg, 'blush') + footer(msg)

ABOUT_BIO = 'אני שולמית אפרהימי, נשואה ואמא לשלושה. כבר קרוב לעשור אני עוסקת במה שאני הכי אוהבת, ומעניקה למאות נשים איכות חיים וביטחון עצמי בעזרת איפור קבוע וטיפולי יופי.'
ABOUT_PHIL = [
  'אני מאמינה שלא כל אחת חייבת לעשות איפור קבוע, ובטח שלא רק כי זה הסטנדרט שהתרגלנו לראות סביבנו.',
  'כשלקוחה שואלת אותי: ״אולי אני צריכה לעשות איפור קבוע בגבות?״, הדבר הראשון שאני שואלת אותה הוא דווקא איך היא מרגישה עם הגבות שלה. האם משהו מפריע לה? האם חסר לה משהו? האם היא מרגישה שהן לא מחמיאות לה כמו שהייתה רוצה?',
  'כי מבחינתי, איפור קבוע הוא לא משהו שעושים כי כולן עושות, אלא כי יש לך רצון אמיתי לשפר, להדגיש או להשלים משהו במראה שלך.',
  'המטרה שלי היא לגרום לך להרגיש טוב יותר, שלמה יותר ובטוחה יותר עם עצמך ועם המראה שלך. ❤']

def about_page():
    msg = 'היי שולמית, הגעתי מהאתר ואשמח לשמוע פרטים על איפור קבוע'
    paras = '\n'.join(f'      <p>{t}</p>' for t in [ABOUT_BIO] + ABOUT_PHIL)
    return head('על שולמית · שולמית אפרהימי', 'שולמית אפרהימי, אומנית איפור קבוע כבר קרוב לעשור, בצפת ובפתח תקווה.', 'about.html',
                'About page of a permanent makeup artist: portrait, her story and her approach.') + header('about.html') + f'''
<section class="sec cream" id="about">
  <div class="wrap about">
    <figure class="about-img"><img src="images/site/shulamit.jpg" alt="שולמית אפרהימי בקליניקה" width="900" height="1200"></figure>
    <div>
      <div class="st start">{ORN}<h1 class="h2">על שולמית</h1></div>
{paras}
    </div>
  </div>
</section>
''' + contact_block(msg, 'blush') + footer(msg)

TILES = [('brows', 'brows.html', 'גבות בשיטת פודרה', 'מילוי חוסרים, צורה וסימטריה', 'images/samples/brows-after.svg'),
         ('lips', 'lips.html', 'פיגמנט שפתיים', 'שפתיים מלאות ואחידות, בגוון רענן', 'images/samples/lips-after.svg'),
         ('lashline', 'lashline.html', 'קו ריסים', 'מסגרת מודגשת לעיניים', 'images/samples/lash-after.svg'),
         ('removal', 'removal.html', 'הסרת איפור קבוע', 'לאיפור קבוע ישן שהכחיל או דהה', 'images/samples/removal-after.svg')]
MORE_TILES = [('makeup', 'makeup.html', 'איפור כלות וערב', 'לכלות ולאירועים', 'images/samples/makeup.svg'),
              ('shaping', 'shaping.html', 'עיצוב ושיקום גבות', 'צורה שמתאימה לפנים', 'images/samples/shaping.svg'),
              ('lift', 'lift.html', 'הרמת גבות וריסים', 'מבט פתוח ומסודר', 'images/samples/lift.svg')]

def tiles_html(items):
    return '\n'.join(f'''      <a class="tile" href="{h}" data-tile="{k}"><span class="tile-img"><img src="{img}" alt="" loading="lazy"></span><span class="tile-txt"><strong>{t}</strong><span>{s}</span></span></a>''' for k, h, t, s, img in items)

BENEFITS = [('הדגשת היופי הטבעי', 'חיזוק תווי הפנים והבלטת היופי שכבר קיים, בלי לשנות את המראה הטבעי.'),
            ('השלמת חוסרים', 'מילוי אזורים דלילים בגבות, יצירת מראה שפתיים מלא ואחיד יותר והדגשת קו הריסים.'),
            ('תיקון אסימטריה', 'יצירת איזון והרמוניה בין שני צדי הפנים.'),
            ('החזרת צבע וחיות', 'רענון גוון השפתיים, שיפור מראה גבות בהירות או דהויות והענקת מסגרת מודגשת לעיניים.'),
            ('חיסכון בזמן', 'פחות התעסקות באיפור בכל בוקר ופחות צורך בתיקונים במהלך היום.'),
            ('מראה מטופח בכל רגע', 'לקום בבוקר עם מראה מסודר ורענן, גם בלי להתאפר.'),
            ('חיזוק הביטחון העצמי', 'להרגיש טוב יותר עם המראה שלך, גם ברגעים הכי טבעיים.'),
            ('שיפור מראה של אזורים שאיבדו מהצורה או מהגוון שלהם', 'למשל גבות שהידלדלו עם השנים או שפתיים שאיבדו את הפיגמנט הטבעי שלהן.')]

def index_page():
    msg = 'היי שולמית, הגעתי מהאתר ואשמח לשמוע פרטים על איפור קבוע'
    gift_msg = 'היי שולמית, אשמח להזמין שובר מתנה'
    tiles = tiles_html(TILES)
    more_tiles = tiles_html(MORE_TILES)
    def ben(i, b):
        return f'      <li><strong>{b[0]}:</strong> {b[1]}</li>'
    ben_top = '\n'.join(ben(i, b) for i, b in enumerate(BENEFITS[:4]))
    ben_rest = '\n'.join(ben(i, b) for i, b in enumerate(BENEFITS[4:]))
    return head('שולמית אפרהימי · איפור קבוע', 'איפור קבוע בעבודת יד של אומנית: גבות בשיטת פודרה, פיגמנט שפתיים, קו ריסים והסרת איפור קבוע ישן. צפת ופתח תקווה.', 'index.html',
                'Home page of a permanent makeup artist in Hebrew: hero with a full-width looping work video under the booking buttons, treatment tiles linking to a page per treatment, benefits, before and after highlights, about, reviews, gift voucher, two clinics and WhatsApp contact. Light cream page with burgundy bars and gold lotus logo.') + header('index.html') + f'''
<section class="hero hero-home">
  <div class="wrap hero-in">
    <div class="hero-text">
      <p class="kicker">איפור קבוע · שולמית אפרהימי</p>
      <h1>יופי טבעי, בקו מדויק</h1>
      <p class="lead">איפור קבוע שמדגיש את מה שיפה בך.<br>גבות, שפתיים או קו ריסים, בעבודה מקצועית, מדויקת ועדינה, כדי שתקומי כל בוקר ותרגישי מטופחת, גם בלי להתאפר.</p>
      <video class="hero-video" id="hero-video" autoplay muted loop playsinline preload="auto" poster="images/site/hero-work-poster.jpg" aria-label="סרטון קצר מעבודה של שולמית: פיגמנט שפתיים" width="960" height="540">
        <source src="images/site/hero-work.webm" type="video/webm">
        <source src="images/site/hero-work.mp4" type="video/mp4">
      </video>
      <div class="row-btns center-sm">
        <a class="btn wa-link" href="{wa(msg)}" target="_blank" rel="noopener">לתיאום תור</a>
      </div>
    </div>
  </div>
</section>

<section class="sec cream" id="treatments">
  <div class="wrap">
    <div class="st">{ORN}<h2>הטיפולים</h2><p>בחרי טיפול כדי לקרוא עליו, לראות תוצאות ולקבל את כל הפרטים</p></div>
    <div class="tiles">
{tiles}
{more_tiles}
    </div>
  </div>
</section>

<section class="sec blush" id="why">
  <div class="wrap">
    <div class="st">{ORN}<h2>למה איפור קבוע</h2></div>
    <ol class="why">
{ben_top}
    </ol>
    <details class="why-more"><summary>לכל היתרונות</summary>
    <ol class="why" start="5">
{ben_rest}
    </ol>
    </details>
  </div>
</section>

<section class="sec cream" id="gallery">
  <div class="wrap">
    <div class="st">{ORN}<h2>לפני ואחרי</h2><p>תוצאות אחרי החלמה</p></div>
    <div class="grid" id="grid" data-limit="6" data-healed="1"></div>
    <p class="sample" id="gallery-sample" hidden>תמונות לדוגמה</p>
    <p class="more"><a class="btn ghost" href="gallery.html">לכל הגלריה</a></p>
  </div>
</section>

<section class="sec blush" id="about">
  <div class="wrap about">
    <figure class="about-img"><img src="images/site/shulamit.jpg" alt="שולמית אפרהימי בקליניקה" width="900" height="1200" loading="lazy"></figure>
    <div>
      <div class="st start">{ORN}<h2>על שולמית</h2></div>
      <p>{ABOUT_BIO}</p>
      <blockquote class="pull">{ABOUT_PHIL[2]}</blockquote>
      <p class="more start"><a href="about.html">עוד על שולמית</a></p>
    </div>
  </div>
</section>

<section class="sec cream" id="reviews">
  <div class="wrap">
    <div class="st">{ORN}<h2>מה אומרות הלקוחות</h2></div>
    <div class="quotes" id="quotes" data-limit="3"></div>
  </div>
</section>

<section class="sec blush" id="gift">
  <div class="wrap gift">
    <img id="gift-img" src="images/site/gift-card.jpg" alt="שובר מתנה של שולמית, עטוף בסרט בורדו" width="900" height="1200" loading="lazy">
    <div>
      <div class="st start">{ORN}<h2 id="gift-title">שובר מתנה</h2><p id="gift-sub">מתנה של יופי, פינוק ואהבה</p></div>
      <p id="gift-text">שובר לאיפור קבוע או לאיפור כלות וערב: מתנה מושלמת לבת הזוג, לאמא, לאחות או לחברה.</p>
      <a class="btn" id="gift-btn" href="{wa(gift_msg)}" target="_blank" rel="noopener">להזמנת שובר מתנה</a>
    </div>
  </div>
</section>

<section class="sec cream" id="clinics">
  <div class="wrap">
    <div class="st">{ORN}<h2>הקליניקות</h2><p>שתי קליניקות: בצפת ובפתח תקווה</p></div>
    <div class="clinics" id="clinic-list"></div>
  </div>
</section>
''' + contact_block(msg, 'blush') + footer(msg)

def write(name, content):
    with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
        f.write(content)
    print('wrote', name)

write('index.html', index_page())
for p in PAGES:
    write(p['page'], treatment_page(p))
for p in OTHER:
    write(p['page'], other_page(p))
write('gallery.html', gallery_page())
write('about.html', about_page())

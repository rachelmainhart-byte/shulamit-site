# האתר של שולמית אפרהימי, איפור קבוע

אתר של עמוד אחד, בעברית, בעיצוב 1ב. בלי שלב בנייה: הקבצים עולים כמו שהם.

## מה יש כאן
- `index.html` – כל הטקסטים הקבועים של האתר.
- `styles.css` – העיצוב. `script.js` – הגלריה, ההמלצות ופרטי הקשר.
- `content/gallery.json` – הגלריה (שולמית מעדכנת מעמוד הניהול).
- `content/testimonials.json` – המלצות (שולמית מעדכנת).
- `content/settings.json` – וואטסאפ, טלפון, מייל, מיקום, שעות, רשתות.
- `images/uploads/` – תמונות ששולמית מעלה. `images/samples/` – תמונות לדוגמה, למחוק כשיש אמיתיות.
- `.pages.yml` – הגדרות עמוד הניהול (Pages CMS).
- `.github/workflows/resize-images.yml` – מקטין כל תמונה שמועלית ומוחק ממנה נתוני מיקום.

## הקמה (פעם אחת, רחל)
1. המאגר `shulamit-site` כבר קיים, פרטי, עם כל הקבצים.
2. כדי שהאתר יעלה לאוויר בחינם ב-GitHub Pages, המאגר צריך להיות ציבורי (Settings ← General ← Change visibility). אחר כך: Settings ← Pages ← Build and deployment: לבחור Deploy from a branch, ענף `main`, תיקייה `/ (root)`, ולשמור. אחרי כמה דקות האתר עולה בכתובת `https://<שם-המשתמש>.github.io/shulamit-site/`.
3. להיכנס ל-https://app.pagescms.org עם חשבון ה-GitHub, לאשר את ההתקנה של Pages CMS על המאגר, ולפתוח אותו.
4. ב-Pages CMS: Collaborators ← Invite collaborator ← המייל של שולמית. היא נכנסת עם המייל, בלי חשבון GitHub.
5. אחר כך, לא חובה: דומיין משלה (Settings ← Pages ← Custom domain).

## שינויים נפוצים
- מספר וואטסאפ: `content/settings.json`, שדה `whatsapp` (ספרות בלבד, עם 972). אפשר גם מעמוד הניהול.
- להסיר את הפס "תצוגה מקדימה": `show_draft_banner` ל-`false`.
- לוגו אמיתי: להחליף את הלוגו הזמני ב-`index.html` (בכותרת ובתחתית) בתמונה, למשל `images/logo.png`.
- טקסטים לדוגמה מסומנים במחלקה `sample` ובמילה "יתווסף". להחליף לפי התשובות של שולמית.

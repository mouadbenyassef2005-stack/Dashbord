# -*- coding: utf-8 -*-
"""Grammatik- und Rechtschreibmodule: Erklaerung (HTML), Uebungen mit Loesungen."""

def A(s, c='ar-m'): return '<span class="ar %s">%s</span>' % (c, s)
def tbl(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % x for x in head)
    r = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % x for x in row) for row in rows)
    return '<table class="%s"><tr>%s</tr>%s</table>' % (cls, h, r)

MODULES = []

# ------------------------------------------------------------------ G1 Hamza
MODULES.append(dict(
 key='G1', title='Hamza: أ إ ؤ ئ ء', arab='الْهَمْزَةُ', week='Woche 6–7',
 intro='''
<p>Die <b>Hamza</b> (ء) ist der Knacklaut („Stimmabsatz“). Sie braucht in der Schrift einen <b>Sitz</b>. Man unterscheidet zwei Arten:</p>
<div class="cols2">
<div class="tip"><b class="t">Hamzat al-qaṭʿ</b> (همزة القطع) – wird <b>immer gesprochen</b> und immer mit Hamza geschrieben: %s %s %s. Beispiele: %s, %s, %s.</div>
<div class="tip"><b class="t">Hamzat al-waṣl</b> (همزة الوصل) – wird nur am Satzanfang gesprochen, <b>ohne Hamza</b> geschrieben (%s): der Artikel %s, Wörter wie %s, Imperative wie %s, Verbformen VII–X wie %s.</div>
</div>
<h4>Wo sitzt die Hamza?</h4>
<p><b>Am Wortanfang:</b> auf oder unter dem Alif – %s bei Fatḥa/Ḍamma, %s bei Kasra. Hamza + langes ā ergibt <b>Alif mit Madda</b> %s (%s, %s).</p>
<p><b>In der Mitte und am Ende</b> richtet sich der Sitz nach dem <b>stärksten Vokal</b> (Kasra &gt; Ḍamma &gt; Fatḥa &gt; Sukūn). Verglichen werden der Vokal der Hamza und der Vokal des Buchstabens davor.</p>
%s
<p class="hint">Merkhilfe: Nach <b>langem Vokal</b> oder nach <b>Sukūn</b> (außer nach Yāʾ-Sukūn in der Wortmitte) steht die Hamza meist <b>auf der Zeile</b> (ء). Am Wortende bestimmt der Buchstabe davor den Sitz.</p>
''' % (A('أ'), A('إ'), A('آ'), A('أَمَانَةٌ'), A('إِيمَانٌ'), A('آمَنَ'), A('ا'), A('الْ'), A('ابْنٌ'), A('اكْتُبْ'), A('اسْتَغْفَرَ'), A('أ'), A('إ'), A('آ'), A('آمَنَ'), A('الْآخِرَةُ'),
  tbl(['Stärkster Vokal', 'Sitz', 'Beispiele', 'Erklärung'],
      [['Kasra', A('ئ'), A('مَلَائِكَةٌ') + ' · ' + A('خَطِيئَةٌ') + ' · ' + A('سَيِّئَةٌ'), 'Hamza mit Kasra oder nach Kasra/Yāʾ'],
       ['Ḍamma', A('ؤ'), A('مُؤْمِنٌ') + ' · ' + A('سُؤَالٌ') + ' · ' + A('يُؤْمِنُ'), 'Hamza mit Ḍamma oder nach Ḍamma'],
       ['Fatḥa', A('أ'), A('سَأَلَ') + ' · ' + A('يَسْأَلُ') + ' · ' + A('قَرَأَ'), 'Hamza und Buchstabe davor mit Fatḥa/Sukūn'],
       ['Sukūn / langer Vokal davor', A('ء'), A('شَيْءٌ') + ' · ' + A('جُزْءٌ') + ' · ' + A('السَّمَاءُ'), 'Hamza steht auf der Zeile']])),
 ex=[
  dict(title='Hamza-Sitz bestimmen', instr='Schreibe jedes Wort richtig mit Hamza und vollständigem Tashkīl. (Die Hamza fehlt in der Vorgabe.)', cols=2, pts='1 Punkt je Wort (Hamza), +1 Zusatzpunkt für den vollständigen Tashkīl',
   items=[(A('مومن'), A('مُؤْمِنٌ') + ' – Ḍamma → ؤ'), (A('سوال'), A('سُؤَالٌ') + ' – Ḍamma stärker als Fatḥa → ؤ'), (A('قران'), A('قُرْآنٌ') + ' – Hamza + langes ā → آ'),
          (A('ايمان'), A('إِيمَانٌ') + ' – Wortanfang, Kasra → إ'), (A('امانة'), A('أَمَانَةٌ') + ' – Wortanfang, Fatḥa → أ'), (A('ملائكة'), A('مَلَائِكَةٌ') + ' – Kasra → ئ'),
          (A('شيء'), A('شَيْءٌ') + ' – nach Sukūn → ء'), (A('جزء'), A('جُزْءٌ') + ' – nach Sukūn → ء'), (A('سماء'), A('سَمَاءٌ') + ' – nach langem ā → ء'),
          (A('سال'), A('سَأَلَ') + ' – Fatḥa/Fatḥa → أ'), (A('يسال'), A('يَسْأَلُ') + ' – Sukūn nach Fatḥa → أ'), (A('قرا'), A('قَرَأَ') + ' – Fatḥa → أ'),
          (A('هيئة'), A('هَيْئَةٌ') + ' – nach Yāʾ-Sukūn (Kasra-Wirkung) → ئ'), (A('خطيئة'), A('خَطِيئَةٌ') + ' – Kasra → ئ'), (A('سيئة'), A('سَيِّئَةٌ') + ' – Kasra → ئ'),
          (A('رؤيا'), A('رُؤْيَا') + ' – Ḍamma → ؤ'), (A('يؤمن'), A('يُؤْمِنُ') + ' – Ḍamma → ؤ'), (A('اخرة'), A('آخِرَةٌ') + ' – Hamza + ā → آ'),
          (A('مسؤول'), A('مَسْؤُولٌ') + ' – Ḍamma → ؤ'), (A('اولئك'), A('أُولَئِكَ') + ' – Wortanfang Ḍamma → أ; Mitte Kasra → ئ')]),
  dict(title='Hamzat al-qaṭʿ oder al-waṣl?', instr='Schreibe „Q“ (qaṭʿ) oder „W“ (waṣl) hinter jedes Wort.', cols=2, pts='1 Punkt je Wort',
   items=[(A('اسْتَغْفَرَ'), 'W – Perfekt der Form X'), (A('أَسْتَغْفِرُ'), 'Q – 1. Person Imperfekt, أَ gehört zur Verbform'), (A('الْعِلْمُ'), 'W – Artikel'),
          (A('إِنَّ'), 'Q'), (A('ابْنٌ'), 'W'), (A('أُمٌّ'), 'Q'), (A('اكْتُبْ'), 'W – Imperativ'), (A('أَكْتُبُ'), 'Q – 1. Person Imperfekt'), (A('اللَّهُ'), 'W'), (A('إِلَى'), 'Q')]),
 ]))

# ------------------------------------------------------------------ G2 Ta marbuta / Ha
MODULES.append(dict(
 key='G2', title='Tāʾ marbūṭa (ة) und Hāʾ (ه)', arab='التَّاءُ الْمَرْبُوطَةُ وَالْهَاءُ', week='Woche 3',
 intro='''
<div class="cols2">
<div class="tip"><b class="t">Tāʾ marbūṭa (ة)</b> – zwei Punkte oben. Endung <b>weiblicher</b> Nomen und Adjektive: %s, %s. Am Wortende gesprochen als <i>-a</i> (in der Pause <i>-ah</i>); in der Genitivverbindung oder vor einem Suffix wird sie zu <b>t</b> und als <b>ت</b> geschrieben: %s → %s.</div>
<div class="tip"><b class="t">Hāʾ (ه)</b> – ohne Punkte. Ein echter Buchstabe: Wortstamm (%s, %s), Pronomen-Suffix <b>ـهُ</b> „sein/ihn“ (%s), Demonstrativa (%s), %s.</div>
</div>
<p><b>Faustregel:</b> Kannst du das Wort in der Pause mit <i>-ah</i> sprechen und ist es weiblich → <b>ة</b>. Ist es das Suffix „sein/ihn“ oder Teil des Wortstamms → <b>ه</b>. Bei Tanwīn-Fatḥ steht <b>kein</b> Alif nach ة: %s.</p>
''' % (A('رَحْمَةٌ'), A('مُؤْمِنَةٌ'), A('رَحْمَةٌ'), A('رَحْمَتُهُ'), A('وَجْهٌ'), A('فِقْهٌ'), A('كِتَابُهُ'), A('هَذِهِ'), A('اللَّهُ'), A('رَحْمَةً')),
 ex=[
  dict(title='Suffix ـهُ („sein“) anfügen', instr='Füge das Suffix ـهُ an. Achte auf die Tāʾ marbūṭa (ة → ت).', cols=2, pts='1 Punkt je Wort',
   items=[(A('رَحْمَةٌ') + ' + ـهُ', A('رَحْمَتُهُ')), (A('نِعْمَةٌ') + ' + ـهُ', A('نِعْمَتُهُ')), (A('تَوْبَةٌ') + ' + ـهُ', A('تَوْبَتُهُ')), (A('صَلَاةٌ') + ' + ـهُ', A('صَلَاتُهُ')),
          (A('آيَةٌ') + ' + ـهُ', A('آيَتُهُ')), (A('مَغْفِرَةٌ') + ' + ـهُ', A('مَغْفِرَتُهُ')), (A('عِبَادَةٌ') + ' + ـهُ', A('عِبَادَتُهُ')), (A('أَمَانَةٌ') + ' + ـهُ', A('أَمَانَتُهُ'))]),
  dict(title='ة oder ه?', instr='Ergänze am Wortende den richtigen Buchstaben (ة oder ه) mit Tashkīl.', cols=2, pts='1 Punkt je Lücke',
   items=[(A('اللَّـ__'), A('اللَّهُ') + ' – ه (Wortbestandteil)'), (A('رَحْمَـ__ رَبِّي'), A('رَحْمَةُ') + ' – ة (weiblich)'), (A('هَذِ__ آيَةٌ'), A('هَذِهِ') + ' – ه (Demonstrativum)'),
          (A('لَـ__ فَضْلٌ كَبِيرٌ'), A('لَهُ') + ' – ه (Suffix „ihm“)'), (A('الْجَنَّـ__ جَمِيلَةٌ'), A('الْجَنَّةُ') + ' – ة (weiblich)'), (A('وَجْ__'), A('وَجْهٌ') + ' – ه (Wortstamm)'),
          (A('حَسَنَـ__'), A('حَسَنَةٌ') + ' – ة (weiblich)'), (A('فِقْ__'), A('فِقْهٌ') + ' – ه (Wortstamm)')]),
 ]))

# ------------------------------------------------------------------ G3 Alif maqsura
MODULES.append(dict(
 key='G3', title='Alif maqṣūra (ى) und Yāʾ (ي)', arab='الْأَلِفُ الْمَقْصُورَةُ وَالْيَاءُ', week='Woche 4',
 intro='''
<p><b>Yāʾ (ي)</b> hat <b>zwei Punkte unten</b> und steht für langes <i>ī</i> (%s) oder den Konsonanten <i>y</i> (%s). <b>Alif maqṣūra (ى)</b> sieht am Wortende aus wie Yāʾ, hat aber <b>keine Punkte</b> und wird als langes <i>ā</i> gesprochen.</p>
%s
<div class="tip"><b class="t">Merke:</b> Vor einem Suffix wird das ى der Partikeln %s, %s und %s zu <b>ـيْ</b> (%s, %s). Bei Nomen und Verben kehrt dagegen das <b>Alif</b> zurück (%s, %s).</div>
<p class="hint">Nach einem Yāʾ steht am Wortende kein ى, sondern Alif: %s, %s.</p>
''' % (A('فِي'), A('يَوْمٌ'),
       tbl(['Fall', 'Schreibung', 'Beispiele'],
           [['Partikeln', 'ى', A('إِلَى') + ' · ' + A('عَلَى') + ' · ' + A('حَتَّى') + ' · ' + A('مَتَى')],
            ['Dritter Wurzelbuchstabe ist ي (Yāʾ-Wurzel)', 'ى', A('هُدًى') + ' · ' + A('رَمَى') + ' · ' + A('يَسْعَى') + ' · ' + A('يَرْضَى') + ' · ' + A('التَّقْوَى')],
            ['Dritter Wurzelbuchstabe ist و (Wāw-Wurzel), nur 3 Buchstaben', 'ا', A('دَعَا') + ' · ' + A('عَفَا') + ' · ' + A('عَصَا')],
            ['Vier und mehr Buchstaben mit ي davor', 'ا', A('الدُّنْيَا') + ' · ' + A('يَحْيَا')],
            ['Langes ī', 'ي', A('فِي') + ' · ' + A('كَرِيمٌ') + ' · ' + A('الَّذِي')]]),
       A('إِلَى'), A('عَلَى'), A('لَدَى'), A('إِلَيْهِ'), A('عَلَيْهِ'), A('هُدَاهُ'), A('رَمَاهُ'), A('الدُّنْيَا'), A('يَحْيَا')),
 ex=[
  dict(title='ى, ا oder ي ergänzen', instr='Ergänze den richtigen Buchstaben am Wortende (ى, ا oder ي).', cols=2, pts='1 Punkt je Lücke',
   items=[(A('هُدَ_'), A('هُدَى') + ' – ى'), (A('يَسْعَ_'), A('يَسْعَى') + ' – ى'), (A('الدُّنْيَ_'), A('الدُّنْيَا') + ' – ا (nach Yāʾ)'), (A('دَعَ_'), A('دَعَا') + ' – ا (Wāw-Wurzel)'),
          (A('عَفَ_'), A('عَفَا') + ' – ا (Wāw-Wurzel)'), (A('رَمَ_'), A('رَمَى') + ' – ى (Yāʾ-Wurzel)'), (A('فِ_'), A('فِي') + ' – ي'), (A('إِلَ_'), A('إِلَى') + ' – ى'),
          (A('التَّقْوَ_'), A('التَّقْوَى') + ' – ى'), (A('يَخْشَ_'), A('يَخْشَى') + ' – ى')]),
  dict(title='Suffix anfügen', instr='Füge das Pronomen-Suffix an. Beachte: ى wird zu ـيْ (Partikel) bzw. kehrt als Alif zurück (Nomen/Verb).', cols=2, pts='1 Punkt je Wort',
   items=[(A('إِلَى') + ' + ـهِ', A('إِلَيْهِ')), (A('عَلَى') + ' + ـهِ', A('عَلَيْهِ')), (A('هُدًى') + ' + ـهُ („seine Rechtleitung“)', A('هُدَاهُ')), (A('رَمَى') + ' + ـهُ („er warf ihn“)', A('رَمَاهُ'))]),
 ]))

# ------------------------------------------------------------------ G4 Schadda / Sukun
MODULES.append(dict(
 key='G4', title='Schadda (ّ) und Sukūn (ْ)', arab='الشَّدَّةُ وَالسُّكُونُ', week='Woche 1',
 intro='''
<div class="cols2">
<div class="tip"><b class="t">Schadda (ّ)</b> verdoppelt einen Konsonanten. Sie kann die Bedeutung ändern: %s (er wusste) – %s (er lehrte), %s (er gedachte) – %s (er erinnerte). Die Schadda steht über dem Buchstaben, der Vokal darüber/darunter: %s.</div>
<div class="tip"><b class="t">Sukūn (ْ)</b> zeigt: Der Konsonant hat <b>keinen</b> Vokal: %s, %s. Ein Wort beginnt nie mit Sukūn; auf einen langen Vokal folgt selten Sukūn auf demselben Buchstaben.</div>
</div>
<h4>Sonnen- und Mondbuchstaben</h4>
<p>Beim Artikel %s wird das Lām vor <b>Sonnenbuchstaben</b> an den folgenden Konsonanten angeglichen: Der Buchstabe bekommt <b>Schadda</b>, das Lām wird nicht gesprochen (%s). Vor <b>Mondbuchstaben</b> bleibt das Lām mit <b>Sukūn</b> (%s).</p>
<table class="tbl-c"><tr><th>Sonnenbuchstaben (14)</th><th>Mondbuchstaben (14)</th></tr>
<tr><td>%s</td><td>%s</td></tr></table>
''' % (A('عَلِمَ'), A('عَلَّمَ'), A('ذَكَرَ'), A('ذَكَّرَ'), A('الصَّبْرُ'), A('صَبْرٌ'), A('مَسْجِدٌ'), A('الْ'), A('الشُّكْرُ'), A('الْقَلْبُ'),
       A('ت ث د ذ ر ز س ش ص ض ط ظ ل ن', 'ar-l'), A('ا ب ج ح خ ع غ ف ق ك م ه و ي', 'ar-l')),
 ex=[
  dict(title='Vollständig vokalisieren (mit Schadda und Sukūn)', instr='Schreibe jedes Wort mit dem Artikel und vollständigem Tashkīl.', cols=2, pts='1 Punkt je Wort',
   items=[(A('الصبر'), A('الصَّبْرُ')), (A('الشكر'), A('الشُّكْرُ')), (A('الرحمة'), A('الرَّحْمَةُ')), (A('التوبة'), A('التَّوْبَةُ')), (A('النار'), A('النَّارُ')), (A('الدنيا'), A('الدُّنْيَا')),
          (A('الذكر'), A('الذِّكْرُ')), (A('الزكاة'), A('الزَّكَاةُ')), (A('الصدقة'), A('الصَّدَقَةُ')), (A('الظلم'), A('الظُّلْمُ')), (A('الثواب'), A('الثَّوَابُ')), (A('الطيب'), A('الطَّيِّبُ'))]),
  dict(title='Sonnen- oder Mondbuchstabe?', instr='Schreibe „S“ (Sonne) oder „M“ (Mond) hinter das Wort.', cols=3, pts='1 Punkt je Wort',
   items=[(A('العلم'), 'M – ع'), (A('الحق'), 'M – ح'), (A('الصلاة'), 'S – ص'), (A('الجنة'), 'M – ج'), (A('الشر'), 'S – ش'), (A('الكتاب'), 'M – ك'),
          (A('النور'), 'S – ن'), (A('القلب'), 'M – ق'), (A('الذنب'), 'S – ذ'), (A('الفضل'), 'M – ف'), (A('الطيب'), 'S – ط'), (A('اليقين'), 'M – ي')]),
  dict(title='Ähnliche Wörter: mit oder ohne Schadda?', instr='Übersetze und achte auf die Schadda.', cols=2, pts='1 Punkt je Wort',
   items=[(A('عَلِمَ') + ' / ' + A('عَلَّمَ'), 'wissen / lehren'), (A('ذَكَرَ') + ' / ' + A('ذَكَّرَ'), 'gedenken, erwähnen / erinnern'),
          (A('دَرَسَ') + ' / ' + A('دَرَّسَ'), 'lernen, studieren / unterrichten'), (A('قَدَرَ') + ' / ' + A('قَدَّرَ'), 'vermögen / bestimmen, schätzen')]),
 ]))

# ------------------------------------------------------------------ G5 Vokale
MODULES.append(dict(
 key='G5', title='Lange und kurze Vokale', arab='الْحَرَكَاتُ وَحُرُوفُ الْمَدِّ', week='Woche 2',
 intro='''
%s
<p>Die langen Vokale werden mit den drei Dehnungsbuchstaben geschrieben. Ein fehlender Dehnungsbuchstabe ändert das Wort oder macht es falsch. Die drei Gruppen merkt man sich am Muster: <b>Fatḥa + Alif</b>, <b>Ḍamma + Wāw</b>, <b>Kasra + Yāʾ</b>.</p>
%s
''' % (tbl(['Kurz', 'Zeichen', 'Lang', 'Schreibung', 'Beispiel'],
           [['a', 'ـَ (Fatḥa)', 'ā', 'ـَا', A('كَتَبَ') + ' → ' + A('كَاتِبٌ')],
            ['u', 'ـُ (Ḍamma)', 'ū', 'ـُو', A('قُلْ') + ' → ' + A('قُولُوا')],
            ['i', 'ـِ (Kasra)', 'ī', 'ـِي', A('رَحِمَ') + ' → ' + A('رَحِيمٌ')]]),
       tbl(['Kurz (Verb / Nomen)', 'Lang (Nomen / Adjektiv)', 'Bedeutung'],
           [[A('عَلِمَ'), A('عَالِمٌ') + ' · ' + A('عَلِيمٌ') + ' · ' + A('عُلَمَاءُ'), 'wissen → Gelehrter · allwissend · Gelehrte'],
            [A('غَفَرَ'), A('غَفُورٌ') + ' · ' + A('غَافِرٌ'), 'vergeben → allvergebend · Vergebender'],
            [A('سَمِعَ'), A('سَمِيعٌ') + ' · ' + A('سَامِعٌ'), 'hören → allhörend · Hörender'],
            [A('كَرُمَ'), A('كَرِيمٌ') + ' · ' + A('كُرَمَاءُ'), 'edel sein → edel · Edle']])),
 ex=[
  dict(title='Fehlende Dehnungsbuchstaben ergänzen', instr='In jedem Wort fehlt ein langer Vokal (ا, و oder ي). Schreibe das Wort richtig.', cols=2, pts='1 Punkt je Wort',
   items=[(A('كِتَبٌ'), A('كِتَابٌ') + ' – Buch'), (A('صَلَةٌ'), A('صَلَاةٌ') + ' – Gebet'), (A('زَكَةٌ'), A('زَكَاةٌ') + ' – Zakat'), (A('نُرٌ'), A('نُورٌ') + ' – Licht'),
          (A('قُلُبٌ'), A('قُلُوبٌ') + ' – Herzen'), (A('كَرِمٌ'), A('كَرِيمٌ') + ' – großzügig'), (A('غَفُرٌ'), A('غَفُورٌ') + ' – allvergebend'), (A('سَمِعٌ'), A('سَمِيعٌ') + ' – allhörend'),
          (A('حَكِمٌ'), A('حَكِيمٌ') + ' – weise'), (A('ثَوَبٌ'), A('ثَوَابٌ') + ' – Lohn')]),
  dict(title='Kurz oder lang? Bedeutung zuordnen', instr='Übersetze die Wörter ins Deutsche.', cols=2, pts='1 Punkt je Wort',
   items=[(A('كَتَبَ') + ' / ' + A('كَاتِبٌ'), 'er schrieb / Schreiber'), (A('عَلِمَ') + ' / ' + A('عَالِمٌ'), 'er wusste / Gelehrter'),
          (A('رَحِمَ') + ' / ' + A('رَحِيمٌ'), 'er erbarmte sich / barmherzig'), (A('صَبَرَ') + ' / ' + A('صَابِرٌ'), 'er war geduldig / geduldig, Geduldiger'),
          (A('قَلْبٌ') + ' / ' + A('قُلُوبٌ'), 'Herz / Herzen'), (A('ذَنْبٌ') + ' / ' + A('ذُنُوبٌ'), 'Sünde / Sünden')]),
 ]))

# ------------------------------------------------------------------ G6 Plural
MODULES.append(dict(
 key='G6', title='Singular, Dual und Plural', arab='الْمُفْرَدُ وَالْمُثَنَّى وَالْجَمْعُ', week='Woche 9',
 intro='''
%s
<p>Gebrochene Plurale (%s) haben keine feste Regel und müssen mit dem Wort gelernt werden. Plurale von Dingen und Tieren werden wie ein <b>weibliches Singular</b> behandelt: %s („die guten Taten sind groß“).</p>
''' % (tbl(['Form', 'Endung', 'Beispiel (Nominativ)', 'Beispiel (Akk./Gen.)'],
           [['Singular', '–', A('مُؤْمِنٌ'), A('مُؤْمِنًا') + ' / ' + A('مُؤْمِنٍ')],
            ['Dual (zwei)', 'ـَانِ / ـَيْنِ', A('مُؤْمِنَانِ'), A('مُؤْمِنَيْنِ')],
            ['Gesunder Plural maskulin (Personen)', 'ـُونَ / ـِينَ', A('مُؤْمِنُونَ'), A('مُؤْمِنِينَ')],
            ['Gesunder Plural feminin', 'ـَاتٌ', A('مُؤْمِنَاتٌ'), A('مُؤْمِنَاتٍ')],
            ['Gebrochener Plural', 'wechselt das Wortgerüst', A('كُتُبٌ') + ' (Bücher)', A('كُتُبًا') + ' / ' + A('كُتُبٍ')]]),
       A('جُمُوعُ التَّكْسِيرِ', 'ar-s'), A('الْأَعْمَالُ الصَّالِحَةُ عَظِيمَةٌ')),
 ex=[
  dict(title='Plural bilden', instr='Schreibe den Plural mit vollständigem Tashkīl.', cols=2, pts='1 Punkt je Wort',
   items=[(A('كِتَابٌ'), A('كُتُبٌ')), (A('رَسُولٌ'), A('رُسُلٌ')), (A('قَلْبٌ'), A('قُلُوبٌ')), (A('ذَنْبٌ'), A('ذُنُوبٌ')), (A('بَيْتٌ'), A('بُيُوتٌ')), (A('يَوْمٌ'), A('أَيَّامٌ')),
          (A('آيَةٌ'), A('آيَاتٌ')), (A('نِعْمَةٌ'), A('نِعَمٌ')), (A('عَمَلٌ'), A('أَعْمَالٌ')), (A('مَسْجِدٌ'), A('مَسَاجِدُ')), (A('نَبِيٌّ'), A('أَنْبِيَاءُ')), (A('فَقِيرٌ'), A('فُقَرَاءُ')),
          (A('يَتِيمٌ'), A('أَيْتَامٌ')), (A('مِسْكِينٌ'), A('مَسَاكِينُ')), (A('أُمٌّ'), A('أُمَّهَاتٌ')), (A('وَلَدٌ'), A('أَوْلَادٌ')), (A('أَخٌ'), A('إِخْوَةٌ')), (A('زَوْجٌ'), A('أَزْوَاجٌ')),
          (A('عَدُوٌّ'), A('أَعْدَاءٌ')), (A('عَالِمٌ'), A('عُلَمَاءُ'))]),
  dict(title='Dual bilden', instr='Bilde den Dual (Nominativ) mit vollständigem Tashkīl.', cols=2, pts='1 Punkt je Wort',
   items=[(A('كِتَابٌ'), A('كِتَابَانِ')), (A('مَسْجِدٌ'), A('مَسْجِدَانِ')), (A('مُسْلِمٌ'), A('مُسْلِمَانِ')), (A('مُؤْمِنَةٌ'), A('مُؤْمِنَتَانِ') + ' (ة → ت)'), (A('آيَةٌ'), A('آيَتَانِ') + ' (ة → ت)')]),
  dict(title='Plural in Gruppen', instr='Welcher Plural ist ein gesunder Plural (G), welcher ein gebrochener (B)? Schreibe G oder B.', cols=3, pts='1 Punkt je Wort',
   items=[(A('مُسْلِمُونَ'), 'G'), (A('كُتُبٌ'), 'B'), (A('حَسَنَاتٌ'), 'G (feminin)'), (A('قُلُوبٌ'), 'B'), (A('صَابِرُونَ'), 'G'), (A('أَوْلَادٌ'), 'B')]),
 ]))

# ------------------------------------------------------------------ G7 Genus
MODULES.append(dict(
 key='G7', title='Maskulinum und Femininum', arab='الْمُذَكَّرُ وَالْمُؤَنَّثُ', week='Woche 8',
 intro='''
%s
<p>Auch ohne ة sind einige Wörter weiblich: %s (Mutter), %s (Feuer), %s (Haus), %s (Seele), %s (Welt/Diesseits). Adjektiv, Verb und Pronomen <b>richten sich</b> nach dem Geschlecht des Nomens.</p>
''' % (tbl(['', 'Maskulinum', 'Femininum'],
           [['Nomen / Adjektiv', A('مُؤْمِنٌ صَادِقٌ'), A('مُؤْمِنَةٌ صَادِقَةٌ')],
            ['Verb (Perfekt)', A('كَتَبَ'), A('كَتَبَتْ')],
            ['Verb (Imperfekt)', A('يَكْتُبُ'), A('تَكْتُبُ')],
            ['Pronomen', A('هُوَ') + ' (er) · ' + A('هَذَا') + ' (dieser)', A('هِيَ') + ' (sie) · ' + A('هَذِهِ') + ' (diese)']]),
       A('أُمٌّ'), A('نَارٌ'), A('دَارٌ'), A('نَفْسٌ'), A('دُنْيَا')),
 ex=[
  dict(title='Adjektive ins Femininum setzen', instr='Bilde die weibliche Form mit vollständigem Tashkīl.', cols=2, pts='1 Punkt je Wort',
   items=[(A('مُؤْمِنٌ'), A('مُؤْمِنَةٌ')), (A('صَادِقٌ'), A('صَادِقَةٌ')), (A('كَرِيمٌ'), A('كَرِيمَةٌ')), (A('صَابِرٌ'), A('صَابِرَةٌ')), (A('شَاكِرٌ'), A('شَاكِرَةٌ')),
          (A('طَيِّبٌ'), A('طَيِّبَةٌ')), (A('مُسْلِمٌ'), A('مُسْلِمَةٌ')), (A('تَائِبٌ'), A('تَائِبَةٌ')), (A('عَالِمٌ'), A('عَالِمَةٌ')), (A('جَمِيلٌ'), A('جَمِيلَةٌ'))]),
  dict(title='Sätze ins Femininum setzen', instr='Schreibe den Satz mit weiblichem Subjekt. Achte auf Verb, Adjektiv und Pronomen.', cols=1, pts='2 Punkte je Satz',
   items=[(A('الطَّالِبُ يَقْرَأُ الْقُرْآنَ.'), A('الطَّالِبَةُ تَقْرَأُ الْقُرْآنَ.')), (A('الْمُسْلِمُ صَابِرٌ وَشَاكِرٌ.'), A('الْمُسْلِمَةُ صَابِرَةٌ وَشَاكِرَةٌ.')),
          (A('الرَّجُلُ يَدْعُو رَبَّهُ.'), A('الْمَرْأَةُ تَدْعُو رَبَّهَا.')), (A('هَذَا الْوَلَدُ صَالِحٌ.'), A('هَذِهِ الْبِنْتُ صَالِحَةٌ.')),
          (A('الْمُعَلِّمُ كَرِيمٌ وَصَادِقٌ.'), A('الْمُعَلِّمَةُ كَرِيمَةٌ وَصَادِقَةٌ.')), (A('كَتَبَ الْأَخُ رِسَالَةً.'), A('كَتَبَتِ الْأُخْتُ رِسَالَةً.'))]),
 ]))

# ------------------------------------------------------------------ G8 Perfekt / Imperfekt
MODULES.append(dict(
 key='G8', title='Vergangenheit und Gegenwart (Perfekt und Imperfekt)', arab='الْمَاضِي وَالْمُضَارِعُ', week='Woche 10–11',
 intro='''
<p>Das <b>Perfekt</b> (%s) beschreibt Abgeschlossenes (Vergangenheit), das <b>Imperfekt</b> (%s) Gegenwart und Zukunft. Die Zukunft wird durch %s oder %s vor dem Imperfekt ausgedrückt. Verneinung: Vergangenheit mit %s + Jussiv (%s) oder %s; Gegenwart mit %s.</p>
%s
<p class="hint">Der Vokal des Imperfekts ist je Verb verschieden und wird mit dem Verb gelernt: %s, %s, %s.</p>
''' % (A('الْمَاضِي'), A('الْمُضَارِعُ'), A('سَـ'), A('سَوْفَ'), A('لَمْ'), A('لَمْ يَصْبِرْ'), A('مَا صَبَرَ'), A('لَا'),
       tbl(['Person', 'Perfekt', 'Imperfekt'],
           [['ich', A('صَبَرْتُ'), A('أَصْبِرُ')], ['du (m.)', A('صَبَرْتَ'), A('تَصْبِرُ')], ['du (f.)', A('صَبَرْتِ'), A('تَصْبِرِينَ')],
            ['er', A('صَبَرَ'), A('يَصْبِرُ')], ['sie (Sg.)', A('صَبَرَتْ'), A('تَصْبِرُ')], ['wir', A('صَبَرْنَا'), A('نَصْبِرُ')],
            ['ihr (m.)', A('صَبَرْتُمْ'), A('تَصْبِرُونَ')], ['sie (m. Pl.)', A('صَبَرُوا'), A('يَصْبِرُونَ')], ['sie (f. Pl.)', A('صَبَرْنَ'), A('يَصْبِرْنَ')]], 'tbl-c'),
       A('كَتَبَ – يَكْتُبُ'), A('ضَرَبَ – يَضْرِبُ'), A('سَمِعَ – يَسْمَعُ')),
 ex=[
  dict(title='Perfekt → Imperfekt (3. Person m. Sg.)', instr='Schreibe die Imperfektform mit vollständigem Tashkīl.', cols=2, pts='1 Punkt je Verb',
   items=[(A('كَتَبَ'), A('يَكْتُبُ')), (A('غَفَرَ'), A('يَغْفِرُ')), (A('شَكَرَ'), A('يَشْكُرُ')), (A('عَلِمَ'), A('يَعْلَمُ')), (A('سَمِعَ'), A('يَسْمَعُ')), (A('رَحِمَ'), A('يَرْحَمُ')),
          (A('خَلَقَ'), A('يَخْلُقُ')), (A('رَزَقَ'), A('يَرْزُقُ')), (A('ذَكَرَ'), A('يَذْكُرُ')), (A('سَجَدَ'), A('يَسْجُدُ')), (A('عَبَدَ'), A('يَعْبُدُ')), (A('ظَلَمَ'), A('يَظْلِمُ'))]),
  dict(title='Verb in der richtigen Form ergänzen', instr='Setze das Verb in Klammern in die verlangte Form mit vollständigem Tashkīl.', cols=1, pts='1 Punkt je Lücke',
   items=[(A('أَنَا ______ اللَّهَ.') + ' (' + A('شَكَرَ') + ', Perfekt)', A('شَكَرْتُ')), (A('هُوَ ______ الْقُرْآنَ.') + ' (' + A('قَرَأَ') + ', Perfekt)', A('قَرَأَ')),
          (A('نَحْنُ ______ إِلَى اللَّهِ.') + ' (' + A('تَابَ') + ', Imperfekt)', A('نَتُوبُ')), (A('هِيَ ______ رَبَّهَا.') + ' (' + A('دَعَا') + ', Imperfekt)', A('تَدْعُو')),
          (A('الطُّلَّابُ ______ الْآيَاتِ.') + ' (' + A('حَفِظَ') + ', Perfekt)', A('حَفِظُوا')), (A('أَنْتَ ______ الْحَقَّ.') + ' (' + A('قَالَ') + ', Imperfekt)', A('تَقُولُ')),
          (A('هُمْ ______ فِي الْمَسْجِدِ.') + ' (' + A('صَلَّى') + ', Imperfekt)', A('يُصَلُّونَ')), (A('أَنْتِ ______ مِنَ الذَّنْبِ.') + ' (' + A('تَابَ') + ', Perfekt)', A('تُبْتِ'))]),
  dict(title='Zeitform wechseln', instr='Setze den Satz in die andere Zeitform (Vergangenheit ↔ Gegenwart).', cols=1, pts='2 Punkte je Satz',
   items=[(A('صَبَرَ الرَّجُلُ.'), A('يَصْبِرُ الرَّجُلُ.')), (A('يَقْرَأُ الطَّالِبُ الْآيَةَ.'), A('قَرَأَ الطَّالِبُ الْآيَةَ.')), (A('شَكَرَتِ الْأُمُّ رَبَّهَا.'), A('تَشْكُرُ الْأُمُّ رَبَّهَا.')),
          (A('نَسْتَغْفِرُ اللَّهَ.'), A('اسْتَغْفَرْنَا اللَّهَ.')), (A('غَفَرَ اللَّهُ لَهُمْ.'), A('يَغْفِرُ اللَّهُ لَهُمْ.')), (A('تَابُوا إِلَى اللَّهِ.'), A('يَتُوبُونَ إِلَى اللَّهِ.'))]),
 ]))

# ------------------------------------------------------------------ G9 Nominal / Verbalsatz
MODULES.append(dict(
 key='G9', title='Nominalsatz und Verbalsatz', arab='الْجُمْلَةُ الِاسْمِيَّةُ وَالْجُمْلَةُ الْفِعْلِيَّةُ', week='Woche 5',
 intro='''
<div class="cols2">
<div class="tip"><b class="t">Nominalsatz (%s)</b> beginnt mit einem Nomen. Er besteht aus <b>Mubtadaʾ</b> (Subjekt) und <b>Khabar</b> (Aussage), beide im Nominativ: %s. Das „ist“ wird nicht geschrieben.</div>
<div class="tip"><b class="t">Verbalsatz (%s)</b> beginnt mit einem Verb: <b>Verb + Fāʿil</b> (Täter, Nominativ) + <b>Objekt</b> (Akkusativ): %s. Steht das Subjekt <b>nach</b> dem Verb, steht das Verb im Singular: %s.</div>
</div>
<p>Steht das Subjekt <b>vor</b> dem Verb, ist der Satz ein Nominalsatz mit einem Verb als Khabar, und das Verb stimmt in Zahl und Geschlecht überein: %s.</p>
''' % (A('جُمْلَةٌ اسْمِيَّةٌ'), A('اللَّهُ غَفُورٌ.'), A('جُمْلَةٌ فِعْلِيَّةٌ'), A('قَرَأَ الطَّالِبُ الْقُرْآنَ.'), A('يَقْرَأُ الطُّلَّابُ'), A('الطُّلَّابُ يَقْرَؤُونَ.')),
 ex=[
  dict(title='Nominal- oder Verbalsatz?', instr='Schreibe N (Nominalsatz) oder V (Verbalsatz).', cols=2, pts='1 Punkt je Satz',
   items=[(A('اللَّهُ غَفُورٌ رَحِيمٌ.'), 'N'), (A('نَقْرَأُ الْقُرْآنَ.'), 'V'), (A('الْعِلْمُ نُورٌ.'), 'N'), (A('تَابَ الرَّجُلُ مِنْ ذَنْبِهِ.'), 'V'), (A('الصَّبْرُ جَمِيلٌ.'), 'N'),
          (A('يَصُومُ الْمُسْلِمُ فِي رَمَضَانَ.'), 'V'), (A('الْجَنَّةُ دَارُ النَّعِيمِ.'), 'N'), (A('شَكَرَ الْعَبْدُ رَبَّهُ.'), 'V'), (A('الْمُؤْمِنُ يَصْبِرُ عِنْدَ الْبَلَاءِ.'), 'N (Khabar ist ein Verbalsatz)'), (A('اسْتَغْفَرَ الرَّجُلُ رَبَّهُ.'), 'V')]),
  dict(title='Mubtadaʾ und Khabar bestimmen', instr='Unterstreiche das Subjekt (Mubtadaʾ) und schreibe die Aussage (Khabar) auf.', cols=1, pts='2 Punkte je Satz',
   items=[(A('اللَّهُ رَحِيمٌ.'), 'Mubtadaʾ: ' + A('اللَّهُ') + ' · Khabar: ' + A('رَحِيمٌ')), (A('الْحَقُّ وَاضِحٌ.'), 'Mubtadaʾ: ' + A('الْحَقُّ') + ' · Khabar: ' + A('وَاضِحٌ')),
          (A('الْقُرْآنُ كِتَابُ اللَّهِ.'), 'Mubtadaʾ: ' + A('الْقُرْآنُ') + ' · Khabar: ' + A('كِتَابُ اللَّهِ')), (A('الدُّنْيَا فَانِيَةٌ.'), 'Mubtadaʾ: ' + A('الدُّنْيَا') + ' · Khabar: ' + A('فَانِيَةٌ')),
          (A('الصِّدْقُ خُلُقٌ جَمِيلٌ.'), 'Mubtadaʾ: ' + A('الصِّدْقُ') + ' · Khabar: ' + A('خُلُقٌ جَمِيلٌ'))]),
  dict(title='Nominalsatz → Verbalsatz', instr='Stelle das Verb an den Satzanfang (beachte die Zahl des Verbs).', cols=1, pts='2 Punkte je Satz',
   items=[(A('الطَّالِبُ يَقْرَأُ الْآيَةَ.'), A('يَقْرَأُ الطَّالِبُ الْآيَةَ.')), (A('الْمُؤْمِنُونَ يَصْبِرُونَ.'), A('يَصْبِرُ الْمُؤْمِنُونَ.') + ' (Verb im Singular)'),
          (A('الْمُسْلِمَةُ تَدْعُو رَبَّهَا.'), A('تَدْعُو الْمُسْلِمَةُ رَبَّهَا.'))]),
 ]))

ORDER = ['G4', 'G5', 'G2', 'G3', 'G9', 'G1', 'G7', 'G6', 'G8']
def ordered():
    d = {m['key']: m for m in MODULES}
    return [d[k] for k in ORDER]

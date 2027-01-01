# True-Crime-Kanal: Produktionsanleitung

## STANDARD FÜR ALLE VIDEOS (Entscheidung des Nutzers, 1.1.2027)
Jedes neue Video, egal ob Rätsel, Grusel, echter Fall oder News, entsteht im Klotz-Stil von `folgen/n01-silvesternacht`. Das ersetzt frühere Angaben zum Bildstil; die Regeln zu Logik, Hook und Faktencheck gelten weiter.
- `scenes.js` beginnt mit `// KLOTZ`, Figuren und Kulissen aus `lib/klotz.js`. Neue Teile dort ergänzen, damit sie wiederverwendbar sind.
- Stimme wie n01: sid 5, speed 1.2, tief 0.93, kurze Pausen. Untertitel groß, weiß mit Gelb.
- Dopaminschleife: Cliffhanger in den ersten Sekunden, Fortschrittsanzeige bis zur Auflösung (Zündschnur, sonst ein zum Thema passendes Gegenstück), alle 2-3 Sekunden ein neues Bild, klare Frage am Ende.
- Rätsel: Hinweise groß und eindeutig zeigen (Gegenstände, Farben, Anzahl, Uhr, Spuren), nicht über feine Mimik.
- Grusel: dunkleres Licht, ruhigere Musik. Echte Fälle: Opfer respektvoll, keine Gags.

Auslöser: Der Nutzer schreibt „Neues Video“. Dann diese Schritte abarbeiten.

1. **Vorbereiten:** `./setup.sh` (nur in einer neuen Umgebung).
2. **Fall wählen:** `faelle.json` lesen, nichts aus `fertig` wiederholen. `python3 viral/viral.py` vergleicht YouTube-Aufrufe
   (braucht `www.youtube.com` in den Netzwerk-Einstellungen), `python3 viral/style.py <videoId>…` zeigt Kapitel und meistgesehene
   Stellen. Wenige Abfragen; blockt YouTube, die letzten Werte nutzen. Nur Muster übernehmen, nie fremde Texte oder Bilder.
3. **Fakten prüfen:** mindestens zwei Websuchen. Umstrittenes im Text als umstritten kennzeichnen. Bevorzugt historische Fälle,
   keine lebenden Privatpersonen als Täter darstellen, keine blutigen Szenen.
4. **Skript** `folgen/NN-name/story.json`: 60–110 s. Pro Zeile `[Sprechtext, Untertitel]`, `*rot*` markiert Wörter.
   Aufbau: stärkster Moment zuerst → wer/wo/wann → Plan → Tat → Wendung → Ermittlung → neue Spur → offene Frage.
   Jeder Satz folgt aus dem vorigen. Kurze Sätze. Englische Namen lautmalerisch schreiben (z. B. „Frenk Morriss“).
5. **Szenen** `scenes.js`: `const HIT=[…]` (Kamerawackeln) und `const S={id(t,p){…}}`, t = Sekunden, p = 0–1.
   Bausteine stehen in `lib/base.js` und den älteren Folgen. Fläche 1080×1920, Untertitel bei y≈1405, Wichtiges zwischen y 200 und 1250.
6. **Ton** `music.py` ist optional, sonst `lib/music_default.py`.
7. **Bauen:** `./build.sh NN-name audio`, dann `test` (Bildübersicht `sheet.jpg` ansehen), dann `video`
   (rendert parallel, mischt, hört per Spracherkennung gegen, `sheet2.jpg` ansehen).
8. **Abgeben:** MP4 schicken, dazu Caption, 4–5 Hashtags, Quellen und unsichere Punkte. `faelle.json` ergänzen, committen.
   An das KI-Label bei TikTok erinnern.

Vorlieben: Stimme klar im Vordergrund, Effekte leise, Musik wie in Folge 2, verständliche Geschichte vor Kürze, kein Budget.
Videos liegen wegen ihrer Größe nicht im Git. Folge 1 ist im alten Stil und nur als Archiv dabei.

## REFERENZ: Folge 8 "Wer tötete Viktor Brandt?" (Vorgabe des Nutzers für alle weiteren Folgen)
Neue Folgen beginnen als Kopie von `folgen/08-viktor-brandt`. Bei Widerspruch gilt dieser Abschnitt vor allen älteren Regeln unten.
1. **Aufbau (70 bis 80 s):** schockierender Satz einer Figur, Uhrzeit und Ort, Tat, zwei bis drei Spuren am Tatort, drei Verdächtige mit je einer Aussage, scheinbares Ende, Wendung ("Dann geht oben das Licht an"), eine klare Frage.
2. **Rätsel:** Die Lösung ist jemand oder etwas, das niemand nennt. Jede Aussage enthält beiläufig einen Beweis. Hinweise nicht nummerieren. Die Auflösung kommt nicht ins Video, sondern nur an den Nutzer, dazu ein Text zum Anpinnen.
3. **Beweisprobe:** Vor dem Bauen eine Liste "Hinweis -> was er beweist". Die Hinweise müssen zusammen genau eine Person ergeben, nicht nur "irgendjemand". Zahlen (Teller, Finger, Kinder) in Text und Bild prüfen.
4. **Text:** kurze Hauptsätze, konkrete Dinge statt Gefühle, kein "sagt sie".
5. **Bild:** Horror-Look, Einblendung oben (2 bis 3 Wörter), Untertitel, Uhr, jeder Hinweis groß im Bild, neues Bild etwa alle 2 bis 3 Sekunden.
6. **Ton:** Erzähler 5, jede Figur eigene Stimme, Stimme klar vorn, Stille vor der Wendung, ein Schreckmoment ganz am Schluss.
7. **Ablauf:** erst Skript mit Auflösung und Beweisliste zeigen, nach Freigabe das Video bauen.

## Neuer Stil (Test in `folgen/stilprobe`, Freigabe durch den Nutzer steht noch aus)
Der Nutzer fand Thorsten einschläfernd. Aus einem viralen Referenzvideo übernommen: leuchtende Figur auf fast schwarzem Grund,
eine durchgehende Welt mit Kamerafahrt statt harter Schnitte, „Du“-Ansprache, sehr kurze Pausen, kleine Untertitel, Rot/Gold nur als
Akzent, große Schlusszeile. Eigenes Merkmal: Streifen und Auge der Figur. `const STYLE={fluss,klein,akzent}` in `scenes.js`,
Stimme über `voice.json` (Supertonic, `sid` 5 = lebendigste Männerstimme; 7 und 8 = tiefer; 1 = Frau).

Lizenzen: Supertonic (Lizenzdatei im Paket: MIT); Stimme Thorsten (CC0), Schriften Anton (OFL) und Special Elite (Apache 2.0), Musik selbst erzeugt.

## Aufbau mit Dopamin-Schleife (ab Folge 4)
Vorlage: `folgen/04-djatlow-pass`. Mehrere Schleifen hintereinander, jede aus vier Schritten:
1. **Einsatz**: Figur zum Mitfiebern, Gefahr, Zeitdruck.
2. **Große Frage**: nur so viel Kontext, dass eine Frage entsteht.
3. **Finte**: alles deutet auf A, dann kommt B.
4. **Rehook**: sofort die nächste Frage.

Weitere Regeln: kurze Sätze, alle 2-3 Sekunden etwas Neues im Bild, Gesicht in Großaufnahme, Farbwechsel (Blau, Orange, Rot, Grün), ein großes Schlagwort pro Szene, Schlussfrage an "du", letztes Bild passt wieder zum ersten.
Bausteine in `lib/base.js`: `hiker`, `head`, `neon`, `storm`, `punch`. Schlagwörter müssen vor dem Szenenende erscheinen (Szenenlängen stehen in der Ausgabe von `audio`).
Theorien immer als Theorien erzählen, unbelegte Zahlen weglassen. Von fremden Videos nur die Machart übernehmen.

## Stimme: Satz für Satz (Pflicht ab Folge 4)
Nutzerkritik an Folge 4: Sätze ohne Punkte, falsche Aussprache ("bergab"). Deshalb `"saetze": true` in `voice.json`: `lib/saetze.py` spricht jeden Satz einzeln mit Pause, nimmt aus bis zu 4 Aufnahmen die sauberste und meldet Problemsätze mit `PRUEFEN`.
- Jede `PRUEFEN`-Zeile ernst nehmen: Abweichungen sind meist echte Aussprachefehler. Wort in `lib/aussprache.json` mit Bindestrich eintragen (`Auto-Unfall`) oder den Satz umformulieren.
- Gesprochener Text und Untertitel brauchen pro Zeile gleich viele Sätze.
- Die Ausgabe von `audio` zeigt Szenenlänge und Satzstarts; Einblendungen danach ausrichten. Dauer: knapp 3 Minuten.
- Miro, Dii und Pavoque nie verwenden (Lizenz verbietet kommerzielle Nutzung).

## Fiktive Gruselgeschichten (ab Folge 5)
Der Nutzer möchte neben echten Fällen auch erfundene Geschichten zum Miträtseln. Vorlage: `folgen/05-vierter-stock`.
- Immer selbst erfinden, im Bild und in der Caption als "Fiktive Geschichte" kennzeichnen. Nie als echten Fall ausgeben.
- Bausteine: unheimliche Regel im ersten Satz, Ich- oder Du-Erzähler, versteckte Hinweise ab Sekunde 1, Wendung nach etwa zwei Dritteln, Ende führt zum ersten Satz zurück, Frage zum Schluss.
- Hinweise und Auflösung müssen logisch zusammenpassen; Auflösung nicht in die Caption schreiben.
- Aufnahmen werden in `.cache/saetze` gespeichert, Änderungen am Bild kosten keine neue Sprachzeit.

## Hook-Regeln (aus vom Nutzer geschickten Beispielen)
- Erster Satz trifft etwas, das der Zuschauer von sich kennt (allein zu Hause, nachts im Aufzug, Klopfen an der Tür), und lässt die Antwort offen. Keine Begrüßung.
- Auflösung (Payoff) erst spät, letzter Satz führt zum ersten zurück.
- Nächstes Format zum Testen: Du-Perspektive, mitlaufender Countdown, viele Gesichter in Großaufnahme, falsches Detail zum Entdecken, am Ende Entscheidung A oder B.

## Rätselfolgen: klare Frage (Pflicht ab Folge 6)
Nutzerkritik an Folge 5: Der Punkt des Videos und die Frage waren nicht verständlich. Vorlage ist jetzt `folgen/06-mama`.
- Genau EINE Frage mit Antwort A oder B. Sie steht spätestens nach 20 Sekunden wörtlich im Video und wird am Ende genauso wiederholt.
- Sagen, was bei einer falschen Antwort passiert. Hinweise zählen und einblenden (HINWEIS 1 ...), jeder in einem Satz verständlich.
- Alle Hinweise müssen auf dieselbe Antwort führen. Das Ende darf offen bleiben, die Lösung gehört nicht in Video oder Caption.
- Zweite Stimme: dritter Wert in einer Textzeile, z. B. `1` für die Frauenstimme.
- Gesamtlänge über 62 Sekunden halten.

## Horror-Look (ab Folge 6, Version 2)
- Nutzerwunsch: dramatischer und gruseliger. Kein Text "Fiktive Geschichte" im Video, das schreibt der Nutzer in die Caption (in der Caption-Vorlage immer mitliefern).
- `horror(S, [Gefahr-Szenen])` legt Korn, dunkle Ränder und rotes Pulsieren darüber, `fratze(...)` ist die wiederkehrende Figur "Der Grinser".
- Kalte, schmutzige Farben (Grüngrau, fahles Gelb), mitlaufende Uhr, Lage wird stetig schlimmer, einmal komplette Dunkelheit, Stille kurz vor dem Schreckmoment ganz am Ende.
- Kein Blut, keine Verletzungen. `"hall": true` gibt der zweiten Stimme Raumhall.
- Nutzer: "noch härter" ist erwünscht (Blitz mit Gesicht hinter dem Zuschauer, Finger an der Tür, Angriff am Schluss), weiterhin ohne Blut.
- Hinweise: höchstens drei, klein eingeblendet. Jeder muss für sich etwas beweisen. Vorbild ist der Test in `06-mama`: Beide antworten richtig, aber die Frage wurde nur laut gestellt, also hört der Schreiber mit.

## Stimmen für Figuren (ab Folge 7)
Dritter Wert einer Zeile = Sprecher: 5 Erzähler, 1 Mama, 7 Tom, 3 Lena, 9 das Wesen. In `voice.json`: `"hall": [9]` nur für diese Stimme, `"tief": {"9": 0.74}` macht sie tiefer und langsamer.
Bildhinweise (Atem, Spange) müssen vor und nach dem Wendepunkt in jeder Szene stimmen, sonst ist das Rätsel unfair.

## Logik-Check vor dem Rendern (Nutzerkritik an Folge 7)
Übernatürliche Regeln immer im ersten Satz aussprechen. Danach die Geschichte als Kette lesen: Jeder Satz muss mit "deshalb" oder "aber" an den vorherigen anschließen. Wer nur den Text kennt, muss wissen: Was ist passiert, wer ist wo, was genau soll ich entscheiden? Bleibt eine Lücke, den Text ändern, nicht auf das Bild hoffen.

## Skripte vom Nutzer (Vorbild: Folge 8)
Der Nutzer schreibt auch selbst Skripte. Möglichst wortgleich übernehmen, nur "sagt sie" streichen, wenn die Figur eine eigene Stimme hat. Aufbau, der ihm gefällt: Verdächtige mit je einer Aussage, die sich verrät, eine vierte Lösung, die niemand nennt, Frage am Schluss. `"telefon": ["szene"]` in `voice.json` gibt Telefonklang.

## Zuschauerdaten und Regeln für Rätsel (1.1.2027)
- Tante Ruth (Folge 12), nach 2 Std.: 620 Aufrufe, 24 Likes, 6 Kommentare, 19,5 s im Schnitt, 16,5 % bis zum Ende. Kurve: 100 % -> 44 % in den ersten 6 s, danach nur langsam fallend.
- Also: in den ersten 3 s Gefahr für den Zuschauer ("du bist der Nächste"), alle 0,3-1 s ein neues Bild. KEIN Countdown und kein stehendes Bild am Anfang.
- Danach langsamer: Figuren einzeln vorstellen, ein Hinweis nach dem anderen, echte Denkpause vor der Frage (story.json: "warte", "pause").
- Schwierigkeit (Nutzerwunsch): Kein Hinweis darf direkt ein Zimmer verraten. JEDE Person hat etwas Verdächtiges. Muster "drei sagen die Wahrheit, der Mörder lügt" mit vier Aussagen; `lib/raetsel.py` sucht Kombinationen, bei denen jede Aussage nötig ist. Ein naheliegender falscher Verdacht soll Diskussionen auslösen, die echte Lösung bleibt eindeutig.
- Pausen (Nutzerwunsch): keine Stille über gut 1 s, auch nicht bei der Denkpause oder beim Lichtausfall. Wer länger grübeln will, drückt selbst auf Pause.
- Rätsel mit den detaillierten Figuren (`// REAL`, lib/real.js); Geschichten und News im Klotz-Stil.
- Nutzerwunsch: Fälle nach dem Prinzip von Mordrätselspielen (Murdoku, A Way Out), aber immer eigene Figuren, Texte und Aufgaben. Eindeutigkeit per Skript durchrechnen.

## Bildqualität (Nutzerwunsch 1.1.2027, Vorbild @kaevoanimates)
- Kein Filmkorn, keine dunklen Ränder (`STYLE.glatt` in klotz.js schaltet beides ab), Rendern in vollen 1080x1920.
- Weich gerundete Kanten, warmes helles Licht, satte Farben, blauer Himmel mit Wolken (`szene({wo:7})`), Figuren mit Kragen, Gürtel, Manschetten.
- Dunkle Szenen über Farbe (Lila, Blau, Orange) statt über Schwarz oder Grau. Staub als undurchsichtige Wölkchen.
- Beim Prüfen immer ein Bild in voller Größe ansehen, auf dem Kontaktbogen sieht man Korn nicht.

## Allegorien auf echte Konflikte (Vorbild: Folge 13)
- Endet ein Video mit "nicht ausgedacht", braucht jedes Bild einen belegbaren Kern. Vorher recherchieren, Abweichungen vom Nutzerskript offen nennen.
- Figuren stehen für Staaten/Militär, nie für ein Volk: keine Flaggen, religiösen Zeichen, Gesichtsklischees oder echten Politiker.
- Tote nicht zeigen (Lichter, leere Stühle, Trümmer). Opfer aller Seiten gleich ernst behandeln.
- Beschreibung kennzeichnet das Video als symbolische Erzählung/Satire.
- Papierdrachen an der Schnur ist die Fortschrittsanzeige; das Mädchen am Ende trägt ihn.

## Serie "In dieser Stadt ..." in 3D (Vorbild: Folge 9)
Eigene Reihe neben den Krimirätseln, Trendvorlage des Nutzers: @jexario (13,9 Mio.). Nur die Machart übernehmen (3D, leuchtende Farben bei Nacht, bewegte Kamera, ein bis zwei Wörter groß in Gelb), nie Figuren oder Texte.
- Beginnt `scenes.js` mit `// 3D`, lädt `build.sh` three.js und `lib/drei.js` (Maschen-Material `wolle`, `puppe`, `faden`, `welt`, `dreh`, `kam`, `bild`). `setup.sh` baut `three-bundle.js`.
- Aufbau: eine unmögliche Regel im ersten Satz, danach Folgen dieser Regel, die immer unheimlicher werden, zum Schluss eine Wendung, die die Regel umdreht. Keine Frage im Video, die Frage kommt in die Beschreibung.
- Aufribbeln und Stricken über Schnittebenen (`clip`). Ein Leitmotiv (roter Faden) in jeder Einstellung.
- Einzelne Bilder vorab prüfen, besonders Hände und einzelne Körperteile. Das volle Rendern dauert deutlich länger als in 2D, deshalb im Hintergrund starten.

## Echte Fälle in 3D (Vorbild: Folge 10)
Dunkle Modellwelt, eine leuchtend orange Figur ohne Gesicht (`mensch`, `lauf`, `sitz` in `folgen/10-lars-mittank/scenes.js`), alle anderen blau. Keine Schockmomente, keine erfundenen Täter oder Zitate.
- Nur erzählen, was mehrere Quellen stützen. Widersprüchliches weglassen oder vorsichtig formulieren, Theorien als Fragen.
- Nachgebaute Kamerabilder mit "NACHGESTELLT" kennzeichnen. Nichts zeigen, was Trauer andeutet, solange jemand vermisst wird.
- Bei Vermissten endet das Video mit dem Polizeikontakt, der auch in die Beschreibung gehört.

## Logikrätsel in 3D (Vorbild: Folge 11)
- Figuren mit Gesicht (`figur`, `kopfB`), Zimmer im Querschnitt (`haus`), Hinweise als Kästen oben (`kasten`, `hinw`). Vor dem Schluss alle Namen und Orte noch einmal als Tafel zeigen, damit man pausieren und mitraten kann.
- Vor dem Bauen alle Möglichkeiten durchrechnen: genau eine Lösung. Im Bild nie zeigen, wer in welchem Zimmer ist.
- Nahaufnahmen: Kameralicht herunterregeln (dritter Wert bei `licht3`), sonst überstrahlt helle Haut.
- Dopamin-Schleife: Jede Szene endet mit einer neuen Frage als Einblendung (WER MACHT SO ETWAS?, WER WAR ES?, HOCHZEITSLIED?, UND DIE 12.?).

## Erzählweise ab Folge 12 (Vorbilder des Nutzers)
- Sprecher tiefer und schneller, kurze Pausen: voice.json wie Folge 12 (speed 1.17, tief 5:0.9, Punkt 0.31 s).
- Konsequent Du-Form, der Zuschauer ist Teil der Szene. Jeder Satz bringt eine neue Information, der letzte Satz dreht alles.
- Titel schon im allerersten Bild. Nach Möglichkeit Endlosschleife (letztes Bild = erstes Bild).
- Figuren mit geformten Gesichtern, Lidern und Atem: `kopfgeo`, `kopf3`, `person` in folgen/12-einer-ist-tot/scenes.js.

## Zweite Nische: News im Klotz-Stil (ab n01)
- Baukasten `lib/klotz.js` (wird eingebunden, wenn scenes.js mit `// KLOTZ` beginnt): `figur, pose, lauf, sitzen, auto, haus, szene, himmel, feuer, rauch, teil, boeller, ort, zahl, ti`. Eigene Blockfiguren, keine fremden Logos oder Avatare.
- Aufbau: Cliffhanger aus einem echten Fall, Zündschnur oben als Fortschritt, 4-5 Stationen mit Ortskarte und großer Zahl, Auflösung, Abstimmungsfrage.
- Vor dem Bau jede Zahl und jeden Ort per Websuche prüfen. Todesfälle ruhig zeigen: kein Gag, kein Opfer im Bild, Musik leise.

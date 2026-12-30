[English](../privacy_policy) | **Deutsch** | [Español](../es/privacy_policy) | [Français](../fr/privacy_policy) | [中文](../zh/privacy_policy) | [한국어](../ko/privacy_policy) | [日本語](../ja/privacy_policy)

# Datenschutzerklärung für Anonymize Faces

**Gültig ab: 19. August 2026**

## Einleitung

Willkommen auf der Datenschutzseite von Anonymize Faces. Wir respektieren Ihre Privatsphäre und setzen uns für ihren Schutz ein. Diese Datenschutzerklärung erläutert, wie wir mit Ihren Daten umgehen, wenn Sie unsere Anwendung nutzen.

## Zusammenfassung

**Anonymize Faces erfasst, speichert oder überträgt keine personenbezogenen Daten.** Die gesamte Gesichts- und Personenerkennung sowie jegliche Anonymisierungsverarbeitung erfolgen lokal auf Ihrem Gerät. Ihre Fotos und Videos – original oder anonymisiert – werden von dieser App niemals irgendwohin hochgeladen.

## Informationen, die wir nicht erfassen

Unsere App wurde mit Datenschutz als zentralem Zweck entwickelt. Wir erfassen Folgendes nicht:

- Persönliche Identifikatoren (Name, E-Mail-Adresse, Telefonnummer usw.)
- Fotos oder Videos, die Sie verarbeiten – sie verlassen Ihr Gerät durch diese App niemals
- Standortdaten
- Geräteinformationen
- Nutzungsanalysen oder Absturzberichte
- Browserverlauf
- Cookies oder Tracking-Daten
- Sonstige personenbezogene Informationen

## Wie die App funktioniert

- Sie wählen Fotos oder Videos über die systemeigene Fotoauswahl von Apple aus. Die App sieht ausschließlich das, was Sie ausdrücklich auswählen – sie erhält niemals allein durch die Installation umfassenden Zugriff auf Ihre gesamte Fotomediathek.
- Gesichts- und Personenerkennung (Apples geräteinternes Vision-Framework) sowie Anonymisierung (geräteinterne Bildverarbeitung, einschließlich geräteinterner KI für den optionalen Modus „Realistic Face“) laufen vollständig lokal auf Ihrem Gerät.
- Anonymisierte Ergebnisse werden in einem separaten Album namens „Anonymized“ in Ihrer Fotomediathek gespeichert. Ihre Originalfotos und -videos werden niemals verändert.
- Nichts davon – weder Ihre Originale noch Ihre anonymisierten Ergebnisse noch irgendetwas dazwischen – wird jemals an uns oder an Dritte übermittelt.

## Gesichtsdaten

Anonymize Faces dient eigens dazu, Gesichter zu erkennen und unkenntlich zu machen. Deshalb erläutert dieser Abschnitt diesen Vorgang in allen Einzelheiten, getrennt von der allgemeinen Zusammenfassung oben.

**Welche Gesichtsdaten entstehen.** Wenn Sie ein Foto oder Video auswählen, wird es von Apples geräteinternem Vision-Framework analysiert, um Gesichter zu finden (`VNDetectFaceRectanglesRequest` und – je nach gewähltem Anonymisierungsstil – `VNDetectFaceLandmarksRequest`). Dabei entstehen ausschließlich geometrische Daten: die Pixelkoordinaten eines Begrenzungsrahmens um jedes Gesicht und, bei einigen wenigen Anonymisierungsstilen, eine kleine Anzahl von Gesichtsmerkmalpunkten (etwa Augenposition oder Gesichtskontur), die nur dazu dienen, die Abdeckung richtig zu formen. Die App erstellt weder ein Gesichts-Embedding noch eine biometrische Vorlage noch eine sonstige Darstellung, die dazu bestimmt ist, eine Person zu identifizieren oder wiederzuerkennen, und anhand dieser Daten lässt sich nicht feststellen, zu wem ein Gesicht gehört.

**Wie sie verwendet werden.** Diese geometrischen Daten werden nur verwendet, um der App mitzuteilen, wo sie über jedem erkannten Gesicht eine Weichzeichnung, eine Verpixelung, eine einfarbige Fläche oder einen KI-generierten Ersatz einfügen soll. Sie werden niemals für Gesichtserkennung im Sinne einer Identifizierung, Identitätsprüfung, Authentifizierung, Werbung, Profilbildung oder einen anderen Zweck verwendet, der über die Erstellung des von Ihnen gewünschten anonymisierten Fotos oder Videos hinausgeht.

**Speicherung und Aufbewahrung.** Diese Gesichtsdaten existieren nur im Arbeitsspeicher, während ein Foto oder Video verarbeitet wird, und werden verworfen, sobald die Verarbeitung dieses Elements abgeschlossen ist – spätestens, wenn die App geschlossen wird. Sie werden niemals separat auf dem Gerätespeicher abgelegt. Dauerhaft gespeichert werden ausschließlich: (1) das anonymisierte Ergebnis, das Sie speichern möchten und das in den erkannten und unkenntlich gemachten Bereichen konzeptbedingt keine ursprünglichen, identifizierbaren Gesichtspixel mehr enthält, und (2) bei Pro-Abonnenten, die die optionale Verlaufsfunktion der App nutzen, ein kleines, herunterskaliertes Vorschaubild desselben bereits anonymisierten Ergebnisses (niemals des ursprünglichen Gesichts) – lokal auf dem Gerät gespeichert und jederzeit innerhalb der App löschbar.

**Weitergabe.** Gesichtsdaten werden niemals an Dritte weitergegeben und niemals irgendwohin übermittelt, auch nicht an uns. Erkennung und Verarbeitung erfolgen vollständig auf dem Gerät; die App führt keine Netzwerkaufrufe durch, die Fotos, Videos, erkannte Gesichtsbereiche oder daraus abgeleitete Daten vom Gerät senden könnten.

**Speicherort.** Nirgendwo außerhalb des Geräts. Alle Gesichtsdaten befinden sich während der Verarbeitung ausschließlich im Arbeitsspeicher Ihres Geräts, auf Hardware unter Ihrer Kontrolle, und nur so lange, wie die Erstellung Ihres anonymisierten Ergebnisses dauert.

**Löschung.** Da Gesichtsdaten niemals über den einzelnen Vorgang hinaus aufbewahrt werden, bei dem sie entstanden sind, gibt es nichts, dessen Löschung Sie gesondert beantragen müssten – sie hören von selbst auf zu existieren, sobald die Verarbeitung des jeweiligen Fotos oder Videos abgeschlossen ist. Anonymisierte Ergebnisse in Ihrer Fotomediathek und Vorschaubilder im Verlauf (die beide niemals die ursprünglich erkannten Gesichtsdaten enthalten, sondern nur das bereits unkenntlich gemachte Ergebnis) können Sie jederzeit über die Fotos-App oder die Verlaufsansicht in der App löschen.

## Foto- und Video-Metadaten

Standardmäßig entfernt Anonymize Faces Standort-, Zeitstempel- und Geräte-Metadaten aus anonymisierten Kopien, bevor diese gespeichert werden. Pro-Abonnenten können optional einen benutzerdefinierten Standort und/oder ein Datum in eine anonymisierte Datei festlegen, anstatt diese Angaben zu entfernen – dies ist ein von Ihnen selbst gewählter Wert, der lokal von der App auf Ihrem Gerät geschrieben wird. Er wird niemals an uns oder an Dritte gesendet.

## Zugriff auf die Fotomediathek

Die App fordert die Berechtigung an, anonymisierte Ergebnisse in einem neuen Fotoalbum zu speichern. Diese Berechtigung wird ausschließlich zum Speichern verwendet. Die Auswahl der zu anonymisierenden Fotos oder Videos erfolgt über die systemeigene Fotoauswahl von Apple, die überhaupt keine Berechtigung für die gesamte Mediathek erfordert.

## App-interner Verlauf (Pro)

Pro-Abonnenten können optional ein lokales Protokoll vergangener Anonymisierungsvorgänge führen (ein kleines Vorschaubild und grundlegende Angaben, keine vollständigen Kopien Ihrer Fotos), um diese später innerhalb der App erneut durchsehen zu können. Dieser Verlauf wird ausschließlich auf Ihrem Gerät gespeichert, niemals übermittelt und kann jederzeit innerhalb der App gelöscht werden.

## Abonnements und Zahlungen

Anonymize Faces Pro ist ein Abonnement mit automatischer Verlängerung, das vollständig von Apple über den App Store und Ihre Apple-ID abgerechnet und verwaltet wird. Wir erhalten, verarbeiten oder speichern Ihre Zahlungsinformationen nicht – diese Transaktion unterliegt Apples eigenen Datenschutzpraktiken. Einzelheiten dazu, wie Apple App-Store-Käufe handhabt, finden Sie in [Apples Datenschutzrichtlinie](https://www.apple.com/legal/privacy/).

## Drittanbieterdienste

Unsere App bindet keine Analyse-, Werbe- oder Tracking-Dienste von Drittanbietern ein. Wir verwenden keine Absturzbericht-Tools, da dies bedeuten würde, dass Daten über Ihr Gerät dieses Gerät verlassen – was dem gesamten Zweck dieser App widersprechen würde.

## Datensicherheit

Da wir keine Ihrer Daten erfassen oder erhalten, besteht kein serverseitiges Risiko, dass diese über uns kompromittiert werden. Die Sicherheit alles dessen, was die App verarbeitet oder speichert, wird durch die integrierten Sicherheitsfunktionen Ihres Geräts geschützt.

## Datenschutz von Kindern

Unsere Anwendung erfasst von niemandem personenbezogene Informationen, auch nicht von Kindern unter 13 Jahren, da sie generell von niemandem personenbezogene Informationen erfasst.

## Änderungen dieser Datenschutzerklärung

Wir können unsere Datenschutzerklärung von Zeit zu Zeit aktualisieren. Über Änderungen informieren wir Sie, indem wir die neue Datenschutzerklärung auf dieser Seite veröffentlichen und das Datum „Gültig ab“ oben aktualisieren.

## Ihre Rechte

Da wir keine personenbezogenen Daten erfassen, liegen bei uns auch keine personenbezogenen Informationen vor, auf die Sie zugreifen, die Sie berichtigen, aktualisieren oder löschen könnten. Alles, was die App verarbeitet oder speichert, verbleibt jederzeit auf Ihrem eigenen Gerät und unter Ihrer eigenen Kontrolle.

## Kontakt

Wenn Sie Fragen zu dieser Datenschutzerklärung haben, kontaktieren Sie uns bitte unter (bitte „(Datenschutz)“ in der Betreffzeile angeben):

- E-Mail: garazraz@outlook.com

## Hinweis zu App-Store-Anforderungen

Diese Datenschutzerklärung wird bereitgestellt, um die Anforderungen des Apple App Store zu erfüllen. Auch wenn wir keinerlei Daten erfassen, verlangt Apple von allen Apps eine Datenschutzerklärung.

[← Zurück zum Support](index.html) | [Nutzungsbedingungen](terms_of_service)

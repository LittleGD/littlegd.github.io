# Kontolöschung bei Mossoming

Du kannst dein Mossoming-Konto und deine Briefdaten direkt in der App löschen oder die Löschung ohne die App im Web oder per E-Mail beantragen. Du musst die App dafür nicht erneut installieren.

## In der App löschen

1. Öffne die Einstellungen in der App.
2. Tippe auf Konto löschen und folge den Schritten zur Bestätigung.
3. Wenn du dich mit Apple angemeldet hast, wird auch der Zugriff von Moss über „Mit Apple anmelden“ widerrufen. Bei einigen älteren Konten kann dafür eine erneute Bestätigung bei Apple nötig sein.

Die Löschung erfolgt sofort, und auch die Entwürfe, die Fokus-Aufzeichnung, das Aussehen deiner Schreibmaschine (Farbe, Modell, Sticker und Effekte) und die Souvenirliste auf deinem Handy werden gelöscht. Auch die Fokus-Sammlung, die mit deinem Konto auf dem Server gespeichert ist, wird gelöscht. Sie lässt sich nicht rückgängig machen. Wenn du ein Mitgliedschafts-Abo hast, kündigt das Löschen deines Kontos es nicht, kündige es also zuerst im App Store oder bei Google Play.

Falls die App keine Antwort auf die Löschung erhalten hat, kann sie die Löschung 90 Tage lang anhand eines Hashs ohne Kontodaten bestätigen.

## Löschung ohne die App beantragen

- **Im Web.** Öffne unsere [Seite zur Beantragung der Kontolöschung](https://moss-clubhouse-api-production.motrix.workers.dev/account-deletion?lang=de) und melde dich mit dem Apple- oder Google-Konto an, das du für Moss verwendet hast. Dort kannst du die Löschung bestätigen oder dir zuerst einen Link an deine hinterlegte E-Mail-Adresse schicken lassen.
- **Per E-Mail.** Schreib von der mit deinem Konto verknüpften E-Mail-Adresse an jmjplearner@gmail.com und bitte um die Löschung.
- **Verifizierung.** Wenn du einen Link per E-Mail anforderst, senden wir ihn an die mit deinem Konto verknüpfte Adresse, auch an eine private Relay-Adresse von Apple. Der Link ist 24 Stunden gültig. Um die Löschung zu bestätigen, melde dich mit dem Apple- oder Google-Konto an, das du für Moss verwendet hast.
- Wir fragen nie nach einem Ausweisdokument, einem Passwort oder dem Inhalt deiner Briefe.
- Du kannst deinen Antrag stornieren, bevor du ihn bestätigst.

## Wie lange es dauert

- Für ein registriertes Konto senden wir die Anweisungen zur Verifizierung innerhalb von 7 Tagen nach deinem Antrag.
- Wir bemühen uns, das Konto innerhalb von 7 Tagen nach der Verifizierung zu löschen.
- Der gesamte Vorgang ist in der Regel innerhalb von 28 Tagen nach deinem Antrag abgeschlossen.
- Private Kopien von Nachrichten, die du über die App gesendet hast, werden separat bereinigt und innerhalb von 7 Tagen gelöscht; erst danach ist die Löschung abgeschlossen.

## Was wir löschen

- Dein Konto, deine Anmeldesitzungen und dein Profil (Sprache, Zeitzone, ungefähre Stadt und Datensätze zur Annahme der Bedingungen) sowie der Relay-E-Mail-Status von „Mit Apple anmelden“
- Sorgenbriefe und Antworten, die du geschrieben hast, ihre Übersetzungen, Prüfergebnisse und Zustelldaten
- Antworten, die du anderen geschrieben hast (sie verschwinden auch aus dem Archiv der anderen Person)
- Mutmach-Briefe, die du geschrieben oder erhalten hast, ihre Übersetzungen sowie Lese- und „Gefällt mir“-Daten
- Briefe an dein zukünftiges Ich und die Fragen auf ihrem Papier, Zusammenfassungskarten, Rückblicke sowie die Anzahl deiner Anfragen nach Fragen, Zusammenfassungskarten und Rückblicken
- Deine Blockierliste und die Push-Tokens für Benachrichtigungen
- Funken, Gegenstände, Outfits, Boxen und Belohnungsverlauf sowie die Bestätigung, dass du mindestens 14 Jahre alt bist
- Fokus-Sammlung (gesammelte Andenken mit dem Zeitpunkt, Gesamtzeit je Fokus-Ort und Tage in Folge)
- Mitgliedschaftsdaten (Produkt, Transaktions-ID oder Kauf-Token, Ablaufdatum). Das Löschen deines Kontos kündigt kein Abo im Store.
- Nachrichten, die du über die App gesendet hast, und ihre privaten Kopien

## Was wir aufbewahren

Einige Datensätze bewahren wir aus Gründen der Sicherheit und der Einhaltung gesetzlicher Vorschriften für einen festgelegten Zeitraum auf und löschen sie danach. Einzelheiten findest du im Abschnitt zur Speicherdauer in unserer [Datenschutzerklärung](/moss/de/privacy/).

- **Meldungen.** Meldungen, die du gemacht hast, und Meldungen zu deinen Inhalten werden ohne Nutzer-IDs bis zu 90 Tage aufbewahrt. Der Grund und die Kopie des Inhalts zum damaligen Zeitpunkt können eine Person weiterhin identifizierbar machen.
- **Einschränkungen und Blockierungen.** Wenn ein Betreiber dein Konto eingeschränkt oder andere es blockiert haben, bewahren wir einen Schlüssel-Hash deiner Apple- oder Google-Anmeldekennung mit dieser Einschränkung und den blockierenden Konten 1 Jahr nach der Löschung auf, damit sie wieder gelten, wenn dieselbe Anmeldung ein neues Konto erstellt. Er enthält keine Konto-ID, keine E-Mail-Adresse und keine Briefe von dir. Die Konten, die dich blockiert haben, werden mit ihren Konto-IDs gespeichert, und jede Blockierung wird entfernt, wenn die Person, die sie gesetzt hat, ihr Konto löscht.
- **Datensätze zu Löschanfragen außerhalb der App.** Werden 90 Tage nach Abschluss der Anfrage aufbewahrt, aber nie länger als 180 Tage nach ihrem Eingang. Wir speichern nicht die E-Mail-Adresse, sondern nur einen Hash.
- **Bereits vergebene Funken.** Funken, die andere für Antworten auf deine Briefe erhalten haben oder weil du dich bedankt oder „Gefällt mir“ getippt hast, bleiben bei ihnen.
- **Datensätze zu erstatteten Käufen.** Die Transaktions-ID und der Zeitpunkt eines erstatteten oder widerrufenen App-Store-Kaufs werden 3 Jahre lang ohne Kontodaten aufbewahrt. Nach 3 Jahren löschen wir die ursprünglichen Transaktions-IDs aus dem Erstattungsdatensatz. Bei Käufen auf Lebenszeit und älteren Käufen unbekannter Art bleiben nur ein Prüfwert ohne Kontoverknüpfung und die Zeitpunkte von Erstattung, Mitteilung und etwaiger Rücknahme erhalten, solange ältere Kaufbelege geprüft werden können.
- **E-Mail.** Was wir per E-Mail ausgetauscht haben, wird für 90 Tage nach Abschluss der Anfrage (höchstens 180 Tage nach Eingang) aufbewahrt.
- **Wiederherstellungsverlauf der Datenbank.** Je nach unserem Servertarif verbleiben gelöschte Daten bis zu 30 Tage im Wiederherstellungsverlauf der Datenbank und verschwinden dann automatisch.
- Informationen, die wir gesetzlich aufbewahren müssen, werden für den vorgeschriebenen Zeitraum aufbewahrt.

## „Mit Apple anmelden“ widerrufen

Wenn du dein Konto in der App löschst, wird auch der Zugriff von Moss über „Mit Apple anmelden“ widerrufen. Wenn du die Löschung außerhalb der App beantragt hast oder der Widerruf nicht bestätigt werden kann, entferne Moss selbst unter „Mit Apple anmelden“ in den Einstellungen deines Apple Accounts. Siehe [„Mit Apple anmelden“ verwalten](https://support.apple.com/de-de/102571). Das ist unabhängig von der Löschung deiner Moss-Daten. Wenn du Moss dort entfernst, solange du noch ein Moss-Konto hast, meldet dich die App auf allen Geräten ab, deine Moss-Daten bleiben aber erhalten. Wenn du deinen Apple Account selbst löschst, informiert uns Apple, und wir löschen dein Moss-Konto.

## Kontakt

Wenn die Löschung nicht funktioniert oder du Hilfe brauchst, schreib an jmjplearner@gmail.com.

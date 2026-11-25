# Meine Lernnotizen: Cross-Sectional Momentum Alpha Research

## 1. Die Forschungsfrage

Das Projekt untersucht:

> Liefert eine monatliche Strategie, die die drei Sektor-ETFs mit der stärksten vergangenen 12-1-Preisentwicklung kauft, nach Kosten attraktive Renditen und statistisch belastbares Alpha gegenüber SPY?

Dabei sind zwei Fragen streng zu trennen:

1. **Hat die Strategie historisch Geld verdient?**
2. **Ist die Rendite nach Berücksichtigung der Markt-Beta und statistischer Unsicherheit überzeugend?**

Die erste Antwort ist ja. Die zweite Antwort ist nein beziehungsweise nicht ausreichend belegt.

## 2. Was Cross-Sectional Momentum bedeutet

Beim Cross-Sectional Momentum vergleichst du mehrere Anlagen **untereinander**:

- Berechne für jeden ETF einen Momentum-Score.
- Sortiere die ETFs nach diesem Score.
- Kaufe die besten drei.
- Halte die übrigen nicht.

Beim Time-Series Momentum aus Projekt 1 wird dagegen jeder Vermögenswert anhand seiner eigenen gleitenden Durchschnitte beurteilt. Dort kann auch kein Asset aktiv sein und das Portfolio vollständig in Cash gehen. Hier sind nach der Warm-up-Phase immer drei Sektoren investiert.

## 3. Die 12-1-Signalformel genau verstehen

Im Rebalancing-Monat \(t\) lautet der Score:

\[
M_{i,t}=\frac{P_{i,t-1}}{P_{i,t-12}}-1.
\]

Wichtig sind die Indizes:

- \(P_{i,t-1}\): Schlusskurs einen Monat vor dem Rebalancing,
- \(P_{i,t-12}\): Schlusskurs zwölf Monate vor dem Rebalancing,
- der aktuelle Monat \(t\) wird ausgelassen.

Deshalb spricht man vom Auslassen des jüngsten Monats. Das kann kurzfristige Reversal-Effekte reduzieren und stellt außerdem sicher, dass alle Signalinformationen vor dem Rebalancing-Schlusskurs bekannt sind.

Ein Test verändert den Preis im aktuellen Monat extrem stark und prüft, dass sich der aktuelle Score dadurch nicht verändert.

## 4. Wie das Portfolio entsteht

Nach der Warm-up-Phase:

1. ETFs absteigend nach Score sortieren.
2. Die besten drei auswählen.
3. Jedes Zielgewicht auf \(1/3\) setzen.
4. Diese Zielgewichte verdienen die Rendite des folgenden Monats.

Beispiel:

```text
Scores: XLK 0,22; XLE 0,18; XLV 0,10; XLP 0,05; übrige niedriger
Zielgewichte: XLK 1/3; XLE 1/3; XLV 1/3; alle anderen 0
```

Gleichgewichtung ist einfach und transparent, aber nicht risikoneutral. Ein volatiler Sektor kann das Portfoliorisiko stärker beeinflussen als ein defensiver Sektor.

## 5. Monatliche Ausführung und Portfolio-Drift

Ein Zielgewicht bei Monat \(t\) verdient die Rendite von \(t\) nach \(t+1\). Während dieses Monats verändern relative Kursbewegungen die tatsächlichen Portfolioanteile.

Vor dem nächsten Rebalancing berechnet die Engine deshalb:

\[
\widetilde w_{i,t}=\frac{w_{i,t-1}(1+r_{i,t})}{1+R_t^{gross}}.
\]

Der nächste Turnover ist die Summe der absoluten Unterschiede zwischen diesen gedrifteten Gewichten und den neuen Zielgewichten. Das verhindert die gleiche Unterschätzung des Handelsvolumens wie in Projekt 1, jetzt aber auf Monatsbasis.

## 6. Transaktionskosten und ihre tatsächliche Wirkung

Die Basisannahme ist 10 bps pro Einheit Turnover:

```text
Kosten = 0,001 × Turnover
Nettorendite = Bruttorendite − Kosten
```

Die durchschnittliche monatliche Turnover-Zahl ist 0,427. Die arithmetische Summe der monatlichen Kostenabzüge beträgt über den Gesamtzeitraum ungefähr 7,12 Prozentpunkte. Das ist keine separate geometrische Kostenrendite.

Annualisierte Gesamtrendite nach Kosten:

- 0 bps: 11,45 %,
- 10 bps: 10,88 %,
- 25 bps: 10,04 %.

Die Kosten senken die Rendite erwartungsgemäß monoton, erklären aber nicht allein die Underperformance gegenüber SPY.

## 7. Warum die Zeiträume getrennt werden

- Development: Februar 2011 bis Dezember 2018,
- Validation: 2019 bis 2021,
- Holdout: 2022 bis 2024.

Die Trennung zeigt, ob Ergebnisse zeitlich stabil sind. Da keine Parameter optimiert wurden, ist sie keine vollständige Trainings- und Modellauswahlstudie.

Nachdem du den Holdout gesehen hast, ist er für weitere Strategieänderungen nicht mehr unangetastet. Wenn du jetzt Top-3 in Top-2 änderst und denselben Holdout erneut auswertest, beginnt ein Auswahlprozess am Testzeitraum.

## 8. Rendite ist nicht Alpha

Die Strategie erzielt über den Gesamtzeitraum 10,88 % annualisiert, SPY dagegen 13,58 %. Eine positive Rendite bedeutet nicht automatisch positive risikoadjustierte Mehrleistung.

Die Regression lautet:

\[
R_t^{Strategie}=\alpha+\beta R_t^{SPY}+\varepsilon_t.
\]

- **Beta** beschreibt die Empfindlichkeit gegenüber SPY.
- **Alpha** ist der durchschnittliche Rest, der nicht durch den geschätzten Marktanteil erklärt wird.
- **R²** beschreibt, wie viel der Stichprobenvarianz durch die Marktrendite erklärt wird.

Das Beta über den Gesamtzeitraum beträgt 0,87. Die Strategie bewegt sich also im Modell etwas weniger stark als SPY, bleibt aber stark aktienmarktabhängig. R² beträgt 0,76.

## 9. Alpha und Unsicherheit

Die annualisierten Alpha-Schätzer sind:

- Development: −2,90 %, p = 0,137,
- Validation: +1,87 %, p = 0,402,
- Holdout: +2,63 %, p = 0,709,
- Gesamt: −0,65 %, p = 0,762.

Kein Schätzer ist statistisch signifikant.

### Was das bedeutet

Die Stichprobe liefert keine ausreichende Evidenz für stabilen positiven oder negativen Alpha.

### Was es nicht bedeutet

Es wird nicht bewiesen, dass Alpha exakt null ist. Besonders im Holdout mit nur 36 Monaten kann der wahre Wert trotz eines positiven Punktschätzers sehr unsicher sein.

Der Holdout-Alpha-Schätzer beträgt monatlich etwa 0,219 %, der HAC-Standardfehler aber etwa 0,581 %. Die Unsicherheit ist also groß relativ zum Schätzer.

## 10. Warum Newey-West-Standardfehler verwendet werden

Klassische OLS-Standardfehler beruhen unter anderem auf besonders einfachen Annahmen über die Fehler. Monatliche Strategie-Residuen können aber:

- unterschiedliche Volatilität aufweisen,
- über mehrere Monate autocorreliert sein.

Newey-West beziehungsweise HAC verwendet eine robuste Sandwich-Kovarianz. Zusätzliche Lags gewichten Autokovarianzen ab; hier werden fünf Lags mit Bartlett-Gewichten verwendet.

**Intuition:** Wenn benachbarte Monatsfehler zusammenhängen, enthalten 36 Beobachtungen weniger unabhängige Information als 36 vollständig unabhängige Beobachtungen. Robuste Standardfehler sollen diese zusätzliche Unsicherheit sichtbar machen.

HAC rettet aber keine falsche Modellform und behebt keine Auswahlverzerrung durch den Research-Prozess.

## 11. Warum 2022 so wichtig ist

Die Jahresrenditen im Holdout sind:

| Jahr | Strategie | SPY |
|---|---:|---:|
| 2022 | +9,09 % | −18,18 % |
| 2023 | +10,33 % | +26,18 % |
| 2024 | +10,93 % | +24,89 % |

Die Holdout-Outperformance entsteht vor allem durch das sehr starke relative Jahr 2022. Danach liegt die Strategie zwei Jahre deutlich zurück. Das ist Regimeabhängigkeit, kein eindeutiger Beleg für jedes Marktumfeld geeignetes Alpha.

## 12. Sektor-Konzentration

XLK wird in 92 von 167 investierten Monaten gehalten. XLY folgt mit 72 Monaten. Da immer drei ETFs gehalten werden, sind mehrere Positionen pro Monat möglich.

Diese Häufigkeit bedeutet, dass ein Teil des Ergebnisses von bestimmten Technologie- und Konsumzyklen abhängen kann. Eine Strategie mit wenigen Sektoren ist nicht automatisch breit diversifiziert.

## 13. Datenqualität und Reproduzierbarkeit

Das Projekt enthält eine feste Datei mit:

- 180 Monaten von Januar 2010 bis Dezember 2024,
- zehn Instrumenten inklusive SPY,
- keinen fehlenden Preisen,
- 80 dokumentierten Rohdateiblöcken mit SHA-256-Hashes.

Der Analysis-Run speichert außerdem den Hash der verarbeiteten Preisdatei und die exakte JSON-Konfiguration.

Die Daten stammen von Yahoo Finance. Anbieter können historische Daten revidieren. Außerdem wurden die neun Sektoren heute ausgewählt, nicht durch ein historisches Point-in-Time-Verfahren. Das ist eine wichtige Limitation.

## 14. Welche Schlussfolgerungen zulässig sind

- Die Strategie war in diesem festen Datensatz profitabel.
- Sie underperformt SPY über den Gesamtzeitraum.
- Sie zeigt deutliche Unterschiede zwischen Marktregimen.
- Kosten reduzieren die Rendite.
- Die Regression liefert kein signifikantes Alpha.

## 15. Welche Schlussfolgerungen nicht zulässig sind

- „Die Strategie besitzt bewiesenes Alpha.“
- „Der Holdout beweist zukünftige Outperformance.“
- „Ein p-Wert von 0,762 beweist Alpha = 0.“
- „Neun heute ausgewählte ETFs repräsentieren den gesamten Aktienmarkt.“
- „HAC macht jede statistische Inferenz zuverlässig.“

## 16. Empfohlene Code-Lesereihenfolge

1. `data.py` – Wie entsteht die monatliche Preismatrix?
2. `signals.py` – Wie werden 12-1-Scores und Top-3-Gewichte gebildet?
3. `portfolio.py` – Wie entstehen monatliche Nettorenditen?
4. `regression.py` – Wie funktionieren Alpha, Beta und HAC?
5. `metrics.py` – Wie werden Performancekennzahlen berechnet?
6. `cli.py` – Wie entstehen Perioden, Sensitivitäten und Berichte?
7. `tests/` – Welche Annahmen werden automatisch kontrolliert?

## 17. Vier Study Sessions

### Session 1: Signal und Portfolio

Erkläre 12-1, Top-3, nächsten Monatsreturn, Drift und Turnover an einem eigenen Zahlenbeispiel.

### Session 2: Statistik

Erkläre Alpha, Beta, R², Standardfehler, p-Wert und HAC ohne Formeln vorzulesen.

### Session 3: Ergebnisse

Lies `docs/results.md` und begründe, warum positive Rendite und Holdout-Outperformance nicht ausreichen.

### Session 4: Interview

Beantworte die Fragen in `INTERVIEW_PREP.md` und achte besonders auf präzise Aussagen zur Unsicherheit.

## 18. Platz für eigene Notizen

```text
Der Unterschied zwischen Rendite und Alpha:

Warum der jüngste Monat ausgelassen wird:

Was HAC verbessert und was nicht:

Warum 2022 die Holdout-Interpretation beeinflusst:

Die drei größten Limitationen:

Eine sinnvolle nächste Untersuchung:
```

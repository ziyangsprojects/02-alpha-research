# Interviewvorbereitung: Cross-Sectional Momentum Alpha Research

## 1. Kurzvorstellung auf Englisch

### 30-Sekunden-Version

“I researched a monthly 12-1 cross-sectional momentum strategy across nine US sector ETFs. The pipeline selects the top three sectors, models drift-aware transaction costs, compares performance with SPY, and estimates market alpha using Newey-West standard errors. The strategy earns 10.88% annualized over the full sample but trails SPY, and its full-sample alpha is statistically insignificant. The project’s main focus is distinguishing positive historical returns from reliable market-adjusted evidence.”

### Zwei-Minuten-Version

“The study uses a fixed monthly Yahoo Finance dataset from 2010 through 2024. At each rebalance, it ranks sector ETFs by the return from month t-12 to t-1, excluding the current month, and assigns equal weights to the top three. Targets earn the next month’s return, and turnover accounts for weight drift before each rebalance.

I evaluate performance in development, validation, and holdout periods and add cost sensitivity at zero, ten, and twenty-five basis points. I also regress monthly strategy returns on SPY returns with five-lag Newey-West standard errors.

The strategy earns 10.88% annualized net over the full period versus 13.58% for SPY. Full-sample annualized alpha is minus 0.65% with a p-value of 0.762. In the 2022–2024 holdout the strategy outperforms, mainly because it gains 9.09% in 2022 while SPY loses 18.18%, but holdout alpha is still insignificant. I therefore interpret the project as evidence of regime-dependent returns, not a robust alpha discovery.”

## 2. Wahrscheinliche Fragen und Antworten

### Frage 1: Was ist der Unterschied zwischen Cross-Sectional und Time-Series Momentum?

**Antwort:** Cross-Sectional Momentum rangiert mehrere Assets gegeneinander und kauft relative Gewinner. Time-Series Momentum bewertet jedes Asset gegenüber seiner eigenen Historie oder einem absoluten Schwellenwert. Mein Projekt hält immer die drei besten Sektoren, während eine Time-Series-Regel auch vollständig in Cash gehen kann.

### Frage 2: Wie ist dein 12-1-Signal exakt definiert?

**Antwort:** Der Score im Rebalancing-Monat t ist P[t-1] / P[t-12] − 1. Der aktuelle Monat t wird nicht verwendet. Die exakten Indizes sind wichtig, weil „12-1“ in verschiedenen Implementierungen unterschiedlich interpretiert werden kann.

### Frage 3: Warum lässt du den jüngsten Monat aus?

**Antwort:** Das entspricht der gewählten Momentum-Spezifikation und reduziert den Einfluss sehr kurzfristiger Reversal-Bewegungen. Zusätzlich sind alle Signaldaten vor dem Rebalancing-Schlusskurs bekannt. Der Test zeigt, dass selbst eine extreme Veränderung des aktuellen Monatspreises den aktuellen Score nicht beeinflusst.

### Frage 4: Wie vermeidest du Look-ahead Bias?

**Antwort:** Der Score verwendet nur Preise bis t-1, und das Zielportfolio bei t verdient erst die Rendite bis t+1. Außerdem bleibt der Datensatz während des Runs fest. Weitere Bias-Quellen wie die heutige ETF-Auswahl werden ausdrücklich als Limitation genannt.

### Frage 5: Wie funktionieren Turnover und Kosten?

**Antwort:** Nach jedem Monat driften die Bestände aufgrund unterschiedlicher Asset-Renditen. Der nächste Turnover vergleicht diese gedrifteten Bestände mit den neuen Zielgewichten. Die Kosten sind die Basisrate multipliziert mit der Summe der absoluten Asset-Gewichtsänderungen und werden von der Bruttorendite abgezogen.

### Frage 6: Wie stark beeinflussen Kosten das Ergebnis?

**Antwort:** Die annualisierte Gesamtrendite beträgt 11,45 % ohne Kosten, 10,88 % bei 10 bps und 10,04 % bei 25 bps. Kosten sind somit relevant, ändern aber nicht die zentrale Schlussfolgerung.

### Frage 7: Warum SPY als Benchmark?

**Antwort:** SPY bietet eine transparente breite US-Aktienmarkt-Benchmark. Die Strategie ist aber konzentrierter und sektorabhängiger. Deshalb wären zusätzliche Benchmarks wie ein Equal-Weight-Sektorportfolio oder risikoadjustierte Allokationen sinnvoll.

### Frage 8: Was ist Alpha in deinem Projekt?

**Antwort:** Alpha ist der Intercept einer Regression monatlicher Strategie-Renditen auf SPY-Renditen. Ich berichte zwölf Mal den monatlichen Intercept als arithmetisch annualisierten Alpha-Wert. Es ist ein Modellrest, nicht automatisch frei verfügbares Geld.

### Frage 9: Was ist Beta und wie groß ist es?

**Antwort:** Beta misst die Sensitivität gegenüber SPY. Über den Gesamtzeitraum beträgt es etwa 0,87. Die Strategie ist damit weiterhin stark aktienmarktabhängig; R² beträgt ungefähr 0,76.

### Frage 10: Warum verwendest du Newey-West-Standardfehler?

**Antwort:** Monatliche Residuen können heteroskedastisch und autocorreliert sein. Newey-West verwendet eine robuste Sandwich-Kovarianz mit abnehmend gewichteten Autokovarianzen. Dadurch werden Standardfehler unter diesen Bedingungen robuster, aber weder Modellfehler noch Research-Selection-Bias verschwinden.

### Frage 11: Was bedeutet der p-Wert von 0,762?

**Antwort:** Der geschätzte Gesamt-Alpha-Wert ist unter dem verwendeten Modell statistisch nicht von null unterscheidbar. Das beweist nicht, dass Alpha exakt null ist. Es bedeutet, dass die Daten keine ausreichende Evidenz für einen stabilen Intercept liefern.

### Frage 12: Ist der Holdout-Alpha von +2,63 % nicht überzeugend?

**Antwort:** Nein, nicht ohne Berücksichtigung der Unsicherheit. Der p-Wert beträgt 0,709 und der monatliche HAC-Standardfehler ist groß relativ zum Schätzer. Außerdem basiert der Holdout auf nur 36 Monaten.

### Frage 13: Wie interpretierst du 2022?

**Antwort:** Die Strategie erzielt +9,09 %, während SPY −18,18 % verliert. Dieses Jahr erklärt einen großen Teil der Holdout-Outperformance. Da die Strategie 2023 und 2024 deutlich hinter SPY bleibt, sehe ich Regimeabhängigkeit statt stabiler Outperformance.

### Frage 14: Warum ist die Strategie trotz positiver Rendite kein Alpha-Erfolg?

**Antwort:** Positive Rendite kann aus allgemeiner Aktienmarktentwicklung und Risikoexposition entstehen. Über den Gesamtzeitraum ist SPY besser und der geschätzte Markt-Alpha sogar leicht negativ und insignifikant. Absolute Profitabilität und risikoadjustierte Mehrleistung sind verschiedene Aussagen.

### Frage 15: Welche Rolle spielt die Sektor-Konzentration?

**Antwort:** Die Strategie hält jeweils nur drei von neun Sektoren. XLK erscheint in 92 von 167 Monaten. Dadurch können einzelne Technologie- oder Konsumregime das Ergebnis stark prägen. Equal Weight reduziert diese Art von Konzentration nicht.

### Frage 16: Welche Bias-Quellen bleiben trotz des Signalschutzes?

**Antwort:** Die heutige Auswahl etablierter ETFs kann Selection und Survivorship Bias erzeugen. Vendor-Revisionen, untersuchte Perioden und informelle Research-Entscheidungen kommen hinzu. Außerdem wurde der Holdout nach dem Report bereits gesehen.

### Frage 17: Warum sind die 13 Tests wichtig?

**Antwort:** Sie prüfen die exakte Signalformel, den Ausschluss des aktuellen Monats, Top-N-Gewichte, monatliches Timing, Kosten, Drift, Leverage-Regeln, Metriken, Regressionskoeffizienten und HAC-Kovarianz sowie den vollständigen CLI-Lauf. Sie sichern Berechnungen ab, ersetzen aber keine empirische Validierung.

### Frage 18: Was würdest du als Nächstes verbessern?

**Antwort:** Zuerst ein breiteres Point-in-Time-Universum und weitere Benchmarks, danach Risiko- und Konzentrationsgrenzen. Für neue Parameterentscheidungen würde ich einen festen Walk-forward-Prozess und einen neuen unangetasteten Datensatz verwenden. Schließlich bräuchte die Execution realistischere Spread- und Slippage-Modelle.

### Frage 19: Würdest du einfach Top-N oder Lookback optimieren?

**Antwort:** Nicht auf dem bereits gesehenen Holdout. Ich würde zuerst eine Hypothese und Suchregeln festlegen, ausschließlich Trainings- und Validierungsdaten verwenden, Multiple Testing berücksichtigen und die finale Auswahl einmal auf neuen Daten auswerten.

### Frage 20: Was war deine wichtigste fachliche Erkenntnis?

**Antwort:** Dass eine positive Backtest-Rendite und sogar eine gute Holdout-Episode noch kein belastbarer Alpha-Nachweis sind. Zeitliche Stabilität, Benchmarks, Unsicherheit, Kosten und Research-Selection müssen gemeinsam bewertet werden.

## 3. Mögliche Vertiefungsfragen

### Warum verwendest du fünf HAC-Lags?

Fünf Lags sind eine feste, moderate Wahl für monatliche Residuen und wurden nicht optimiert. Eine Sensitivitätsanalyse über mehrere Lag-Längen wäre sinnvoll. Entscheidend ist, die Wahl nicht anhand des attraktivsten p-Werts auszuwählen.

### Warum annualisierst du Alpha mit 12α?

Das ist eine transparente arithmetische Annualisierung des Regressionsintercepts. Eine geometrische Umwandlung wäre eine andere Darstellung und ist für den Intercept nicht dieselbe Größe. Deshalb ist die verwendete Konvention explizit dokumentiert.

### Wie würdest du Volatility Targeting ergänzen?

Man könnte beispielsweise eine ex ante aus vergangenen Renditen geschätzte Portfoliovolatilität verwenden und die risikobehaftete Allokation auf eine Zielvolatilität skalieren. Dabei braucht man Leverage- und Cash-Grenzen sowie einen klaren Schutz gegen Look-ahead. Erst danach würde ich prüfen, ob risikoadjustierte Ergebnisse robuster werden.

### Wie würdest du Multiple Testing behandeln?

Zuerst die Zahl und Reihenfolge der Experimente dokumentieren und den Suchraum begrenzen. Danach kommen je nach Fragestellung strengere Signifikanzkontrollen, kombinierte Validierungsverfahren oder vor allem neue unangetastete Daten infrage. Ein nachträglich ausgewählter niedriger p-Wert ist ohne Kontext wenig aussagekräftig.

## 4. Antworten, die du vermeiden solltest

- „Die Strategie hat bewiesenes Alpha.“
- „Der p-Wert beweist, dass Alpha null ist.“
- „Der Holdout war nach allen weiteren Änderungen weiterhin unangetastet.“
- „Newey-West löst alle statistischen Probleme.“
- „Die positive 2022-Rendite beweist krisensichere zukünftige Performance.“
- „Die 13 Tests sind 13 verschiedene Strategien.“

## 5. Abschließender Selbsttest

1. Wie lautet die exakte 12-1-Formel?
2. Warum ist positive Rendite nicht dasselbe wie Alpha?
3. Wie entsteht Turnover nach Portfolio-Drift?
4. Was zeigt der p-Wert von 0,762 und was nicht?
5. Warum ist der Holdout-Alpha trotz +2,63 % unsicher?
6. Welche Rolle spielt 2022?
7. Welche drei Bias-Quellen bleiben bestehen?
8. Wie würdest du die Studie erweitern, ohne den alten Holdout weiter zu optimieren?

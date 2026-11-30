# Architektura lib-plot

Jedna warstwa Python: walidacja przenośnego kontraktu, transformacja współrzędnych, renderery SVG/HTML. HTML zawiera autonomiczny skrypt kursora czasu i odtwarzania; nie wymaga serwera, CDN ani runtime Python. Model i generowanie danych pozostają po stronie lib-sim lub innych producentów. Brak zależności od CV, ML i symulatorów. [API](docs/contracts.md), [runbook](docs/runbook.md), [bezpieczeństwo](SECURITY.md).

Opcjonalne zdarzenie aktualizacji Y pozwala zaufanemu kodowi demonstratora zmieniać dane w istniejącym wykresie bez zależności od modelu domenowego.

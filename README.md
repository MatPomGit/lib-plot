# lib-plot

Lekka biblioteka Python 3.11+ do renderowania przenośnych danych badawczych. SVG oraz samodzielny HTML z wyborem ścieżki, suwakiem czasu, Play/Pause i Reset. Raport nie wymaga sieci ani Pythona; Android może używać lokalnego HTML w przeglądarce/WebView (test fizyczny pozostaje otwarty).

```bash
python -m pip install .
python -m lib_plot demo.json demo.html
python -m lib_plot demo.json demo.svg
python -m unittest discover -s tests -v
```

Dane przykładowe generuje `python -m lib_sim --output demo.json` z biblioteki [lib-sim](https://github.com/MatPomGit/lib-sim). Nie jest ona obowiązkową zależnością. HTML odtwarza gotowe trajektorie, nie przelicza modelu w przeglądarce. API: render_svg, render_html. [Kontrakt](docs/contracts.md) · [Runbook](docs/runbook.md) · [Licencja](LICENSE). Brak zatwierdzonego wydania.

Od 0.2.0: stały zakres osi Y i zdarzenie przeglądarkowe `lib-plot:replace-y` do aktualizacji wartości bez przeładowania. Szczegóły w kontrakcie.

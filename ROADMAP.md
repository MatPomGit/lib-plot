# lib-plot: roadmapa

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P0 (zacząć teraz)
**Szacunek:** 2–3 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

## Punkt wyjścia

0.2.0: renderery SVG/HTML, odtwarzanie offline i aktualizacja wartości przy stałej osi Y. Otwarte #3 obejmuje także propozycje, które nie są konieczne do odbioru linii.

Wersja źródłowa zapisana w metadanych: `0.2.0`.

Źródła: [main 63ecad5c33](https://github.com/MatPomGit/lib-plot/commit/63ecad5c331783f14e313ead28a85afe6cac3cb5) · [README](https://github.com/MatPomGit/lib-plot/blob/63ecad5c331783f14e313ead28a85afe6cac3cb5/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-plot/blob/63ecad5c331783f14e313ead28a85afe6cac3cb5/PROJECT_STATE.yaml) · [kod](https://github.com/MatPomGit/lib-plot/blob/63ecad5c331783f14e313ead28a85afe6cac3cb5/src/lib_plot/__main__.py) · [Issue #3](https://github.com/MatPomGit/lib-plot/issues/3).

## Kolejność realizacji

1. **Pierwsze zadanie.** Zbudować wheel i uruchomić CLI na JSON v1 wygenerowanym przez `lib-sim` na przypiętych SHA. SVG ma opisy osi i jednostki, HTML działa bez sieci.
2. **Weryfikacja.** Sprawdzić Play/Pause/Reset, zmianę ścieżki, aktualizację `replace-y`, escaping oraz stabilność osi. Udokumentować osobno test lokalnego HTML na realnym Androidzie, bez emulowania dowodu urządzeniowego.
3. **Odbiór i dalszy zakres.** Przypiąć zgodną parę wersji, dodać przykład i zebrać odbiór. XY oraz PNG/PDF tylko pod konkretnego odbiorcę.

## Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.

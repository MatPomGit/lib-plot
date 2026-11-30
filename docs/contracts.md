# API

render_svg(data) i render_html(data) przyjmują słownik z schema_version=1 (int), synthetic (bool), title, x_label, y_label (1–120 znaków) i traces (1–8 ścieżek). Ścieżka: name (1–100 znaków), x i y (listy 2–10001 elementów, skończone liczby o module do 1e100, x ściśle rosnące). Dodatkowe metadane nie są renderowane. Błąd kontraktu: ValueError. Zwracany jest tekst Unicode. SVG zawiera osie i jednostki, HTML zawiera dodatkowo legendę, wybór ścieżki, kursor, odtwarzanie i reset. Odtwarzanie 80 ms na próbkę jest poglądowe, nie oznacza rzeczywistej częstotliwości. Nie ma połączeń sieciowych. Tekst jest escapowany; osadzany JSON nie zawiera surowych znaczników. Dane syntetyczne oznaczane jawnie. Brak obliczeń modelu, odtwarzanie gotowych danych.

## Aktualizacja wykresu w przeglądarce

Opcjonalne `y_range: [min,max]` ustala niezmienny zakres osi Y, obejmujący wszystkie wartości. Zaufany kod strony może wysłać `window.dispatchEvent(new CustomEvent("lib-plot:replace-y", {detail: arrays}))`. Tablice Y muszą odpowiadać istniejącym ścieżkom i długościom X, zawierać skończone liczby w granicach osi. Niepoprawne zdarzenie nie zmienia wykresu. Poprawne zatrzymuje odtwarzanie, zastępuje wartości i resetuje kursor. Nie zmienia nazw ani metadanych. Biblioteka nie wykonuje modelu domenowego.

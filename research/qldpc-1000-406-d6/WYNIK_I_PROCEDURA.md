# Dokładna odległość kodu CSS na 1000 kubitach

**Wynik.** Dla ustalonych macierzy kodu `[[1000,406,6]]` zachodzi **d_X = d_Z = d = 6**. Kod ma 1000 kubitów fizycznych i 406 logicznych. Najmniejszy nietrywialny operator logiczny działa na sześciu kubitach.

## Co zostało udowodnione

Autor kodu, @hirobumii, opublikował [macierze i dwa operatory wagi sześć](https://github.com/unitaryfoundation/qldpc-challenge/pull/3863). Każdy z nich ma zerowy syndrom i leży poza odpowiednią przestrzenią stabilizatorów. To daje górną granicę sześć.

Henryk Soboń przedstawił 28 października 2026 r. [dowód dolnej granicy](PROOF.md) przygotowany z pomocą GPT. Dla wskazanych macierzy żaden niezerowy wektor o wadze od jednego do pięciu nie należy do odpowiedniego jądra. Obie granice wyznaczają dokładną odległość.

Autor kodu niezależnie sprawdził argument, sformalizował go w Lean i zgłosił certyfikat. Projekt przyjął [PR #4226](https://github.com/unitaryfoundation/qldpc-challenge/pull/4226) 30 października 2026 r.

## Dlaczego dolna granica wynosi sześć

W każdym sektorze rozpatrujemy macierz o 900 kolumnach typu VV i 100 typu CC. Kolumna VV odpowiada krawędzi w jednym z trzech rozłącznych grafów. Kolumna CC wyznacza parę końców w każdym z nich. Aby syndrom zniknął, wierzchołki nieparzystego stopnia wybranych krawędzi VV muszą w każdym grafie pokrywać się z końcami występującymi nieparzystą liczbę razy w wybranych kolumnach CC.

| Liczba wybranych kolumn CC | Dlaczego łączna waga nie może wynosić od 1 do 5 |
| --- | --- |
| 0 | Niepusty zbiór krawędzi o parzystych stopniach zawiera cykl. Każdy cykl ma co najmniej sześć krawędzi. |
| 1 | W każdym grafie trzeba połączyć dwa końce. Najmniejsza suma trzech odległości wynosi 7 w obu sektorach. Do dowodu wystarcza 5. |
| 2 | Każdy graf wymaga co najmniej jednej krawędzi. Do dyspozycji są najwyżej trzy. Żadna z 4950 par nie daje po dwa końce we wszystkich trzech grafach jednocześnie. |
| 3, 4 lub 5 | Cykle odpowiednich permutacji mają długość 20. Tak mały, niepusty zbiór nie może być niezmienniczy. Potrzebna jest co najmniej jedna krawędź w każdym grafie, więc łączna waga wynosi co najmniej sześć. |

Pełny dowód zawiera definicje grafów, sprawdzenie równoważności przestrzeni wierszy i przejście od obu sektorów do odległości kwantowej. Wniosek dotyczy ustalonego modelu stabilizatorowego. Nie wyznacza odporności konkretnego urządzenia ani czasu dekodowania.

## Jak sprawdzić wynik

Pobierz [pakiet weryfikacyjny](../../MathemaSpace_D6_PUBLIC.zip), rozpakuj go i uruchom w jego katalogu poniższe polecenie. Wystarczy Python od wersji 3.10 z biblioteką standardową. Po pobraniu pakietu obliczenia działają bez internetu.

```sh
python3 independent_check.py --math-only --out rerun
```

Porównaj `rerun/independent_check.json` z dołączonym `results/independent_check.json`. Oczekiwane rangi wynoszą 297 i 297, a liczba kubitów logicznych wynosi 1000 − 297 − 297 = 406. Program sprawdza oba operatory wagi sześć oraz założenia lematu dla obu sektorów. W próbie kontrolnej odrzuca podstawioną permutację identycznościową.

Plik `MANIFEST_SHA256.json` pozwala sprawdzić zgodność plików z wykazem. Uzasadnienie matematyczne wyniku podają lemat i analiza przypadków w [tekście dowodu](PROOF.md).

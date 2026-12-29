# Budowa i instalacja pakietu (`wheel` / `uv add` / `pip install`)

Projekt jest już skonfigurowany jako standardowy pakiet Pythona (`src/` layout + `hatchling` w [pyproject.toml](../pyproject.toml)), z nazwą dystrybucji **`PyFilmWeb`** i modułem do importu **`pyfilmweb`**.

> W pakiecie znajduje się marker PEP 561 (`src/pyfilmweb/py.typed`), więc `mypy` i `pyright` w projektach korzystających z biblioteki automatycznie rozpoznają adnotacje typów.

---

## 1. Budowa paczki (`.whl` i `.tar.gz`)

W katalogu głównym tego repozytorium uruchom:

```bash
uv build
```

Polecenie tworzy dwa artefakty w katalogu `dist/` (ignorowanym przez Git):

- `dist/pyfilmweb-0.2.0-py3-none-any.whl` — paczka binarna **wheel** (zalecana do instalacji).
- `dist/pyfilmweb-0.2.0.tar.gz` — paczka źródłowa **sdist**.

Opcjonalny podgląd zawartości wheel (sprawdzenie, że nie wyciekły testy ani przykłady):

```bash
uv run python -m zipfile -l dist/pyfilmweb-0.2.0-py3-none-any.whl
```

Przed kolejną budową po zmianie wersji warto wyczyścić stare artefakty:

```bash
rm -f dist/*.whl dist/*.tar.gz && uv build
```

---

## 2. Dodanie pakietu do innego projektu

Wybierz jeden z 4 wariantów w zależności od tego, jak pracujesz:

### A. Instalacja z lokalnego pliku `.whl` (zamrożona wersja)

Dobry wybór, gdy chcesz przenieść gotowy artefakt lub nie mieć zależności od ścieżki do kodu źródłowego.

**Z `uv` (w katalogu docelowego projektu; podstaw ścieżkę do katalogu, w którym znajduje się projekt `FilmWebAPI`):**

```bash
uv add <sciezka-do-FilmWebAPI>/dist/pyfilmweb-0.2.0-py3-none-any.whl
```

`uv` dopisze wpis do `pyproject.toml` i zaktualizuje `uv.lock` (np. pod `[tool.uv.sources]` z polem `path`).

**Z `pip`:**

```bash
pip install <sciezka-do-FilmWebAPI>/dist/pyfilmweb-0.2.0-py3-none-any.whl
```

*(Zależności `httpx` i `pydantic` zainstalują się automatycznie na podstawie metadanych paczki.)*

---

### B. Instalacja lokalna w trybie `editable` (aktywny rozwój)

Najwygodniejsze, gdy rozwijasz ten pakiet równolegle z innym projektem na tej samej maszynie — zmiany w `src/pyfilmweb/` są widoczne od razu bez ponownego budowania wheel.

**Z `uv`:**

```bash
uv add --editable <sciezka-do-FilmWebAPI>
```

**Z `pip`:**

```bash
pip install -e <sciezka-do-FilmWebAPI>
```

---

### C. Instalacja bezpośrednio z repozytorium Git (zalecane między maszynami / CI)

Po wypchnięciu kodu do repozytorium Git (np. GitHub / GitLab) i otagowaniu wersji (`git tag v0.2.0 && git push --tags`):

**Z `uv`:**

```bash
# konkretny tag (powtarzalne buildy):
uv add "PyFilmWeb @ git+https://github.com/prokulski/PyFilmweb.git@v0.2.0"

# albo gałąź main:
uv add "PyFilmWeb @ git+https://github.com/prokulski/PyFilmweb.git@main"
```

**Z `pip`:**

```bash
pip install "PyFilmWeb @ git+https://github.com/prokulski/PyFilmweb.git@v0.2.0"
```

Dla prywatnego repozytorium użyj URL SSH: `git+ssh://git@github.com/prokulski/PyFilmweb.git@v0.2.0`.

---

### D. Publikacja do indeksu (PyPI / prywatny rejestr)

Jeśli chcesz instalować po samej nazwie `uv add PyFilmWeb` / `pip install PyFilmWeb`:

```bash
uv build
uv publish
```

*(Dla prywatnego rejestru podaj `--publish-url` oraz token przez zmienną środowiskową `UV_PUBLISH_TOKEN`.)*

---

## 3. Sprawdzenie instalacji w docelowym projekcie

```bash
uv run python -c "import pyfilmweb; print(pyfilmweb.__file__, pyfilmweb.FilmwebClient)"
# lub przy pip:
python -c "import pyfilmweb; print(pyfilmweb.__file__, pyfilmweb.FilmwebClient)"
```

---

## 4. Aktualizacja wersji

1. Podnieś `version` w [pyproject.toml](../pyproject.toml) (np. `0.2.0` → `0.2.1`).
2. Uruchom testy i linter: `uv run ruff check . && uv run pytest`.
3. Zbuduj nową paczkę: `rm -f dist/*.whl dist/*.tar.gz && uv build`.
4. W docelowym projekcie zainstaluj nowy wheel (albo zaktualizuj tag w `uv add ...@v0.2.1`).
   - Przy tym samym numerze wersji i lokalnym `.whl` w `uv` może być potrzebne `uv sync --reinstall-package pyfilmweb` (lub `pip install --force-reinstall --no-deps ...whl`).

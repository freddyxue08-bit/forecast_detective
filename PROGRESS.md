# Forecast Detective — Learning Progress

Tracker kept by Claude (the learning coach). You write the code; this file records where we are.

## How we work
- One branch per week (`week-1-engine`, ...), one PR per week, commit after every task.
- Each task: concept → example (not the answer) → task → "done when" check.
- Hints start small and get bigger only if you're still stuck.
- Code review after each task; you fix the issues yourself.
- Interview "why" quiz at the end of each week.

## Plan (about 7 h/week; originally 4 weeks, extended 2026-12-21 after finals, no fixed end date)
- **Week 1, Puzzle engine:** 1.1 repo setup · 1.2 explore Open-Meteo · 1.3 `build_clues()` · 1.4 pytest + fixtures · 1.5 distance/bearing (test-first) · 1.6 city list + loader · 1.7 PR + quiz
- **Week 2, API + DB:** 2.1 Postgres in Docker · 2.2 SQLAlchemy models · 2.3 Alembic + seed · 2.4 `GET /puzzle/today` · 2.5 `POST .../guess` · 2.6 API tests · 2.7 puzzle generation + mocking
- **Week 3, Players + frontend:** 3.1 hashing + signup · 3.2 login/JWT · 3.3 streaks/stats · 3.4 leaderboard · 3.5 clues UI + chart · 3.6 guess UI + share
- **Week 4, Ship it:** 4.1 GitHub Actions CI · 4.2 Dockerfile · 4.3 deploy (Render + Neon) · 4.4 safe daily puzzle creation · 4.5 polish + README · 4.6 mock interview

## Design decisions
- 2026-11-24: The answer is a **city** (feedback = distance in km + compass direction).
- 2026-11-24: Sky/nature photo is a **stretch goal**, not part of the core game.

## Log

### 2026-11-24: Task 1.1 ✅ DONE
- `main` and `week-1-engine` pushed to GitHub (freddyxue08-bit/forecast_detective), both at `063c6f3`.
- Learned along the way: VS Code "New File" uses the selected folder; `.gitignore` patterns and `#` comments; `pip freeze >`; `>` vs `>>`; `git branch -m old new` vs renaming the current branch; remotes and `push -u`.
- Claude wrote: README polish, final `.gitignore` (explained line by line), the push commands (explained).

Task 1.1 details:
- Done: folder `~/forecast_detective` and venv created and activated.
- Found in review: `README.md` was created *inside* `.venv/` instead of the project root. The `.gitignore` you pasted is the one Python creates automatically inside `.venv/`. There is no root `.gitignore` yet.
- Learned: what `.gitignore` is for (rebuildable files, generated files, secrets, editor clutter). First attempt contained the explanation text instead of patterns; `#` comments are the fix.
- README: finished (Claude did the wording/formatting polish at your request; it's docs, not code).
- `.gitignore`: v3 had inline comments (`.venv #...`), which Git reads as part of the pattern, so nothing matched. Claude wrote the final version at your request and explained each line. Key lessons: `#` is a comment only at the start of a line; a trailing `/` means folder; `.env` holds secrets.
- Done: `httpx` installed, `requirements.txt` via `pip freeze` (learned: dependencies), git init, first commit `063c6f3` (only the 4 right files tracked, so `.gitignore` works ✓), branch `week-1-engine` ✓.
- Still to do: rename `master` → `main`, create GitHub repo, add remote, push both branches.
- Update: README moved to the root ✓. Root `.gitignore` created but **empty (0 bytes)**, probably not saved yet.
- Still to do: write your own root `.gitignore`, install `httpx` + `requirements.txt`, `git init`, commit, push to GitHub, create branch `week-1-engine`.

### Task 1.2: Explore Open-Meteo ✅ DONE 2026-11-27 (commit `5492226`, pushed)
- Fixtures: `toronto_2025.json` (max 36.0 °C, 817.2 mm rain) and `cairo_2025.json` (max 43.9 °C, 8.8 mm rain), 365 days each, no gaps.
- Habit to watch: commit messages must describe that commit (`e4f1a2d` reused an old message).
- Mini-quiz asked: why fixtures? why `params=`? what the empty-200 response teaches.

Task 1.2 details:
- Goal: `scripts/explore_weather.py` geocodes a city, fetches a year of daily weather, prints a summary, and saves raw JSON to `tests/fixtures/`.
- 2026-11-26, step 1 ✅: geocoding works and prints `Toronto, Canada: 43.70643, -79.39864`.
  - Learned: reading API docs (endpoint / params / response shape / errors), nested access (dict key → list index → dict key), storing results in variables, dict keys vs list positions, f-strings.
  - Watch-outs: run the code before asking for a check; key typos (`lattitude`); quotes around strings.
- 2026-11-26, step 2 ✅: chained request fetches 2025 daily weather and prints 5 daily keys + `365`.
  - Learned: parallel lists, reading tracebacks (last line + your file's line), the crash line isn't always the cause line, 400 errors show the built URL, `%2C` = comma, multi-line params dicts.
  - Claude laid out both params dicts with blanks at your request; you filled them.
- 2026-11-27, step 3 (almost): hottest day + total rain printed (Toronto: 2025-06-24, 36.0 °C; 817.2 mm); `CITY` constant; `tests/fixtures/toronto_2025.json` saved (lowercase). Left: second city fixture, commit + push.
  - Learned: `max` / `.index` / `sum` / `round`, `with open(..., "w")` + `json.dump`, constants in CAPS, lowercase filenames (Linux is case-sensitive), `+` = space in URLs.

- Mini-quiz result: 1.5/3. Fixtures = fast, offline, repeatable tests; `params=` = readable + safe URL encoding; a 200 status doesn't prove the content is right, so validate it. Re-ask at the end of week 1.

### Task 1.3: `build_clues()` (started 2026-11-27)
- Parts: 1.3a hottest/coldest/total rain · 1.3b daylight hours · 1.3c monthly average highs.
- Contract: `{"hottest": {"date", "temp_c"}, "coldest": {"date", "temp_c"}, "total_rain_mm"}` (1.3b/c will add more keys).
- 2026-11-27: you wrote the logic (max/min/.index/sum, all correct) after a first attempt with C-style `{}` braces. Learned: Python functions use `:` + indentation, parameters are plain names, functions only use their own input, importing a script runs it, read tracebacks bottom-up.
- Claude did the readability refactor at your request: variables first, then `return {...}`; `response` renamed to `weather`; `print` moved out of the `with` block. This also removed the broken placeholder dict (it was a set, not a dict).

- 1.3a ✅ (not committed yet): you fixed both remaining bugs yourself (pass `["daily"]`, `round(..., 1)`); Claude re-applied the readability refactor on top. Output: hottest 2025-06-24 36.0 °C, coldest 2025-03-02 -20.1 °C, rain 817.2 mm.

- 1.3a committed `41a485d`.
- 1.3b ✅ `b7e450f` (committed + pushed by Claude at your request): `seconds_to_hours` helper, `daylight_hours` added to the contract. Toronto 8.9–15.4 h, Cairo 10.2–14.1 h (closer to the equator = smaller gap). Learned: helper functions, `git restore` for an accidentally changed fixture, `git add <file>` instead of `git add .`.
  - Review comments still open: move `seconds_to_hours` above `build_clues`; tidy spacing (`=` spaces, 2 blank lines between functions, the `daylight_hours` dict layout). A formatter (ruff) comes in week 4.

- 1.3c ✅ (not committed yet): `monthly_averages(dates, values)` groups by month with `zip` + a dict of lists, then averages months 1–12 with `range(1, 13)`. Contract key `monthly_avg_high_c`. Toronto [-2.4 … 28.2 … 0.5], Cairo [21.7 … 39.3 … 21.9].
  - Bugs you hit and understood: `date[5-7]` (= `date[-2]`) vs `date[5:7]`; storing the function instead of calling it (`<function ...>`); a key nested in the wrong dict because of messy formatting; a list shadowing its function's name.
  - Claude typed the last three fixes after you explained each one correctly (the "why" of shadowing: the list hides the function's name inside the function).
- `build_clues` contract is now complete: `hottest`, `coldest`, `total_rain_mm`, `daylight_hours`, `monthly_avg_high_c`.

- 1.3c committed `437a663`.

### Task 1.4: First tests (started 2026-11-28)
- 1.4a ✅ (not committed yet): pytest 9.2.0 installed + in `requirements.txt`; `tests/test_clues.py` has 2 passing tests for `seconds_to_hours` (3600 → 1, 5000 → 1.4). Run with `python -m pytest` (`-v` lists each test).
  - Learned: `assert`, pytest discovery (`test_*.py` / `test_*`), reading a collection error (`collected 0 items`, `E` lines), `from app.clues import ...`, a "rounds" test must use a value that needs rounding, `assert` without parentheses.
- 1.4a committed `f1240ac`.
- 1.4b ✅ (not committed yet): 8 tests pass. `load_daily(city)` helper; tests follow prepare → call `build_clues` → check; two relationship tests (Cairo drier; Cairo's daylight gap smaller).
  - Learned: test the *function's output*, not the raw data; contract keys, not API keys; values vs one-item lists.
  - Open: "break it on purpose" (`max` for coldest) still to do. Small nits: split the long line in the daylight test, remove the unused `monthly_averages` import and the copied `# 1 + 2` comments.

- 1.4b committed `b3348c4`.

### Task 1.5: Distance + direction, test-first
- 2026-11-29, 1.5a 🟢: `tests/test_geo.py` written first (saw the red: `No module named 'app.geo'`), then `app/geo.py` `distance_km`. 12 tests pass. Not committed yet.
  - Learned: TDD red → green → refactor; `pytest.approx` (always name `abs=`, since a bare second arg is `rel`); `sin(x) ** 2`, not `sin ** 2(x)`; test files import the tool + the function under test, not maths helpers.
  - Refactor step done ✅ `7f60089` (pushed). The refactor first broke it (radians applied twice → London–Paris 6.0 km, i.e. 57× too small); the known-value tests caught it, while the same-point and symmetric tests stayed green. Lesson: you need known-value tests *and* relationship tests.
- 2026-11-29, 1.5b in progress: tests written (red seen ✅). Claude fixed the mechanical slips at your request (`** 2`, double `% 360`, `DIRECTIONS` constant, 135 → 148) and **restored the four "due" test coordinates**, which had been changed to match the buggy output. Rule: never change a test's expected facts to make code pass.
  - Concept bugs: you asked twice, so Claude fixed them and explained each line: (1) `bearing_deg` now converts `lat1`, `lat2` and Δλ to radians (`phi1`, `phi2`, `dlon`), with `x`/`y` named like the formula; (2) `compass_direction` uses `round(bearing / 45) % 8`. **21 passed.** Not committed yet.
  - Re-check in the week 1 quiz: why radians? why `round` and not `//`? why `% 8`?
- 1.5b committed + pushed `34ddf1d`. Task 1.5 ✅.

### Task 1.6: City list (started 2026-11-29)
- 1.6a: `scripts/build_cities.py` reads `data/city_names.txt` ("City, Country" per line), geocodes each name, and writes `data/cities.csv` (name, country, latitude, longitude, population). Start with 10 names you pick; Claude supplies the rest of the ~150-name list once the script works.
- 2026-11-29, 1.6a ✅ (not committed yet): Claude wrote `data/city_names.txt` (171 cities, each checked against the API; fixed the country spellings for Amsterdam/Istanbul/Ankara/Kinshasa, removed Hong Kong because it has no country). You wrote `scripts/build_cities.py` (geocode, read_names, write_csv with `csv.DictWriter`). Claude added retries (`try`/`except httpx.TransportError`, `for ... else`) at your request. The full run needed 14 retries, all recovered → `data/cities.csv`: 171 rows, no duplicates, no missing countries, 41 south of the equator.
  - Learned: reading files line by line, `.strip()`, CSV + `DictWriter`, `.get(key, default)`, `encoding="utf-8"`, opening with `"w"` wipes the file immediately, positional vs keyword arguments, real networks fail, so retry.
- 1.6a committed `f9d3a56`.
- 2026-11-30, 1.6b ✅ 28 tests pass (not committed yet): `load_cities(path)` with `csv.DictReader` + `float`/`int` conversion; 7 data-validation tests.
  - Learned: CSV gives back strings; DictReader rows are dicts (`row["name"]`, not `row[0]`); a set for duplicates; pytest ignores return values, so only `assert` can fail a test; call the function (`load_cities()`), don't reference it.
  - Leftovers to fix in the PR review: create `north`/`south`/`toronto` before their loops (otherwise `UnboundLocalError` instead of a clean failure); split the long dict line in `load_cities`; call `load_cities()` once per test.

- 1.6b committed `81864ca`.

### Task 1.7: First PR + week 1 quiz
- 2026-11-30: PR #1 opened (`week-1-engine` → `main`), https://github.com/freddyxue08-bit/forecast_detective/pull/1. Description: what / why / how tested (Claude polished the wording; facts fixed: great-circle distance, bearing ≠ haversine).
- Review given in chat. Blocking: (1) initialize `north`/`south`/`toronto` in test_cities; (2) explore_weather.py overwrites fixtures on every run; (3) build_cities `geocode` crashes with an unclear `KeyError: 'results'` when a name isn't found. Should-fix: long lines (cities.py:8, clues.py:15, test_clues.py:40), copied hint comments, call `load_cities()` once per test. Open question: `monthly_averages` with a missing month.
- Review fixes pushed: `5a21186` (safe test asserts, fixtures protected with `os.path.exists`) and `2c7c641` (geocode checks `"results"` before indexing). A first version checked `"name"` and rejected every city; caught by testing the happy path. Lesson: test both the error path and the happy path; a check must come before the line that would crash.
- Week 1 quiz asked (2026-11-30): pure functions & testing; haversine vs a straight line; retries and catching only `TransportError`. Bonus re-ask: why fixtures.
- Quiz result: about 2/3. Q2 (haversine) ✅. Q1 (pure function) answered with the fixtures reason; the missing part is testability (same input → same output, call it directly with data, no setup) and reuse (tests, scripts, and the API in week 2). Q3 (retries) ✅ for "why retry"; missing "only catch `TransportError`" because retrying bugs or bad input never helps and would hide real errors. Re-ask Q1 and Q3 at the end of week 2.
- Then: merge the PR into `main` on GitHub, then `git checkout main` + `git pull`.

- ✅ PR #1 merged into `main` (`838ba23`). **Week 1 done.**

## Week 2: API + database (branch `week-2-api`)
### Task 2.1: PostgreSQL in Docker (started 2026-11-30)
- Setup: Docker Desktop is installed on Windows, but the `docker` command isn't available in WSL yet. Turn on Docker Desktop → Settings → Resources → WSL integration → Ubuntu.
- Goal: `docker-compose.yml` with a `postgres:17` service, credentials from `.env` (gitignored) + a committed `.env.example`, a named volume for the data. Connect with `psql`, create/insert/select/drop a practice table.

- 2026-11-30: on `week-2-api` ✅, Docker works in WSL (29.5.3) ✅, `.env` is ignored by git ✅. First `docker-compose.yml` draft: service still named `cache`, only the password variable, port `"5432-5432"` (a range, so a random host port, not `5432:5432`), anonymous volume instead of a named one. `.env` and `.env.example` are still empty.

- 2026-12-01: compose file fixed (Claude fixed the `POSTRES_USER` typo), `.env` filled, container `forecast_detective-db-1` is Up on port 5432 ✅. `.env.example` is still empty.

- Committed + pushed `c5b6430`. ⚠️ `.env.example` was committed with what looks like a real password instead of a placeholder, and it's now public on GitHub. Response: change that password anywhere else it's used, put a placeholder in `.env.example`, give the local DB a new password (`docker compose down -v` + `up -d`, since the DB is empty). Lesson: once a secret is pushed, rotate it; deleting it later doesn't remove it from git history.

- 2026-12-01: secret clean-up ✅ `5027438`: placeholder in `.env.example`, a new local password in `.env` (different from the leaked one), volume recreated with `down -v`. The `forecast` role and database exist. Still for you: change the leaked password anywhere else you used it.
  - Tip: `.env` was saved with Windows CRLF line endings. Docker copes, but shell scripts don't. In VS Code, click "CRLF" in the bottom-right status bar → "LF" for files in WSL.

- 2026-12-01: `psql` practice ✅ (practice table with Toronto + Cairo), volume test ✅ (data survived `down` → `up`). Gotcha: psql waits silently without a `;` (prompt `forecast-#`).
  - Mini-quiz: SERIAL PRIMARY KEY 🟡 (missed: SERIAL = the database auto-numbers 1, 2, 3…; PRIMARY KEY = unique + never NULL row id); NOT NULL 🟡 (the insert failed because `name` is NOT NULL and no name was given); `-v` deletes the volume ✅.
- **Task 2.1 ✅ done.**

### Task 2.2: SQLAlchemy models
- 2026-12-01, 2.2a ✅ `7400e55` (pushed): SQLAlchemy 2.1.9 + psycopg 3 + python-dotenv; `DATABASE_URL` in `.env` (+ placeholder in `.env.example`); `app/db.py` (engine, SessionLocal, Base); `python -m scripts.check_db` prints PostgreSQL 17.12.
  - Learned: ORM = classes ↔ tables; engine / session / Base; database URL anatomy; `os.environ["NAME"]` fails fast when missing.
- 2026-12-01, 2.2b ✅ (not committed yet): `app/models.py` creates `cities`, `puzzles`, `guesses` with the right primary keys, foreign keys, unique constraints (`cities.name`, `puzzles.day`) and the `created_at` default. Bugs on the way: the column named `date` shadowed the `date` type (renamed to `day`); `relationship()` missing; `Guess` FK pointed at the wrong table and had a copied `clues` column. Committed + pushed `3c31c16`, `practice` table dropped. **Task 2.2 ✅.** Open: spacing nits (leave them for the ruff formatter in week 4), answer "what must the API not send?".

### Task 2.3: Alembic + seeding
- 2026-12-01, 2.3a ✅ (not committed yet): Alembic 1.20.1; `env.py` imports `Base`, `DATABASE_URL` and `app.models`, sets `target_metadata = Base.metadata` and takes the URL from `.env` (the `alembic.ini` URL stays a placeholder, so no password gets committed). First migration `cb41771b8887` creates cities → puzzles → guesses; `alembic current` = head; `create_tables.py` deleted.
  - Question asked: why does `downgrade()` drop guesses → puzzles → cities, in that order?
- 2.3a committed `7ea4e19`.
- 2026-12-01, 2.3b ✅ (not committed yet): `scripts/seed_cities.py` reuses `load_cities()`, checks by name with `select()`, `session.add(City(**city))`, commits once, prints after the commit. Run 1: Added 171; run 2: Added 0; `count(*)` = 171; Toronto id 1.
  - Bug on the way: `City(**city)` without `session.add` → said "Added 171" twice and saved nothing. The second run (idempotency check) exposed it. Lesson: check the data actually arrived, not what the script says.
- **Task 2.3 ✅** (once committed).

- 2.3b committed `c5ffd9f`. Task 2.3 ✅.

### Task 2.4: `GET /puzzle/today`
- 2026-12-01, 2.4a ✅ (not committed yet): `fastapi[standard]` 0.165 installed; `app/main.py` with `GET /health` → `{"status": "ok"}`; `/docs` works. Nit: put the decorator directly above the `def` (no blank line in between).
- 2.4a committed `0d74803`.
- 2026-12-01, 2.4b in progress. Step 1 `scripts/make_dev_puzzle.py` drafted but not working yet: (a) line 15 builds a `select(...)` but never runs it, so wrap it in `session.scalar(...)`; (b) line 16 calls `load_cities("Toronto")` but should use the `load_daily("toronto")` defined above it (lowercase, matching the filename); (c) add the "puzzle for today already exists → print + skip" check; (d) print a message after the commit. Update 2: `get_db` ✅, endpoint structure ✅; line 18 compares `Puzzle.day == Puzzle` (should be today's date). `make_dev_puzzle.py` still not working (parentheses around `select`, "toronto" vs "Toronto", `load_cities` instead of `build_clues(load_daily(...))`, no skip check); a fill-in skeleton was given in chat.
- Update 1: `app/schemas.py` `PuzzleOut` ✅ (day + clues, `from_attributes`). `get_db` not in `db.py` yet. `app/main.py` has two loose lines at the bottom (`Session= Depends(get_gb)`, `select(Puzzle)`) that crash the import (`NameError: Depends`); replace them with the endpoint skeleton from the 2026-12-01 chat.
- 2026-12-02, 2.4b ✅ (not committed yet): `GET /puzzle/today` live, returning `{"day": "2026-12-02", "clues": {...}}` with no city name and no `city_id`. Dev puzzle id 1 = Toronto.
  - Bugs on the way: `select(Puzzle)` instead of `select(City)` → `None`; `Puzzle.day == Puzzle` / `date.day` instead of `date.today()` (a quiet 404, then the `[parameters:]` line in the error showed the value actually sent); a dev server suspended with Ctrl+Z (state `T`) held port 8000, and `kill -9` was needed because a suspended process ignores a normal kill.
- Task 2.4 ✅ once committed.

- 2.4 committed `8ab2af6`.

### Task 2.5: `POST /puzzle/today/guess` ✅ `232db72`
- 2026-12-02: Cairo → 9205.8 km NW, correct false; Toronto → correct true; Atlantis → 404; wrong body → 422 (automatic). Guesses are stored with the right `puzzle_id` and `city_id`.
  - Bugs on the way: copying the pets example too literally; `obj["field"]` vs `obj.field` (objects use dots); `puzzle_id=guessed.id`, caught by the foreign key (Cairo → 500); `correct` compared with itself (always True); then city id vs puzzle id, right only by coincidence (both 1). Lesson: tests with one data point can pass by coincidence, so 2.6 needs a puzzle whose answer isn't city #1.
  - Open design question: a correct guess returns direction "N" (distance 0 has no direction).
- 2.5 plan was:
- Request body `GuessIn {city: str}`, response `GuessOut {city, distance_km, direction, correct}`; reuse `distance_km` / `bearing_deg` / `compass_direction`; store a `Guess` row; 404 for an unknown city. The 6-guess limit moves to week 3 (it needs users).
### Task 2.6: API tests
- 2026-12-03, 2.6a ✅ `cdbb0c6` (pushed): `forecast_test` database + `TEST_DATABASE_URL`; `tests/conftest.py` with a `db` fixture (create_all → yield session → drop_all) and a `client` fixture (`app.dependency_overrides[get_db] = lambda: db`); `tests/test_api.py` with `test_health` + `test_today_puzzle_404_when_none`. **30 passed**, dev DB untouched (2 puzzles, 171 cities, 0 guesses), no tables left in `forecast_test`.
  - Learned: fixtures + `yield` (setup/cleanup), `conftest.py`, dependency overrides, `lambda`, `TestClient` takes endpoint paths, "is the code wrong or the test wrong?".
  - Claude fixed a shadowing bug in its own conftest skeleton (`import app.models` replaced the FastAPI `app` → `from app import models`).
- 2026-12-06, 2.6b part 1 ✅ (not committed yet): `puzzle_today` fixture (Toronto, Cairo, Lima → the answer Lima is id 3, fake clues) + `test_today_puzzle_hides_the_answer` (200, clues match, no `city_id`, no "Lima" anywhere). **31 passed.** Re-explained what a fixture is ("prep work a test asks for by name"). Fixed on the way: `lima.city_id` → `lima.id`; `client.get(fixture)` → `client.get("/puzzle/today")`.
- 2026-12-07, 2.6b part 2 ✅ (not committed yet): 6 POST tests (wrong guess Toronto → 6203.7 km S, correct false; correct guess Lima; unknown city 404 with detail; bad body 422; guess saved in the DB via `db.scalars(select(Guess)).all()`; no puzzle → 404 with a specific detail). **37 passed. Task 2.6 ✅** once committed.
  - Learned: `client.post(url, json=...)`, reading the DB inside a test, a 404 test can pass for the wrong reason (wrong URL) unless you check the detail. Nits: rename `test_unkown_city`, `is False` instead of `== False`.
  - Open question: which test catches the old "city id vs puzzle id" bug?

- 2.6 committed + pushed `ecd0e29` (both nits fixed). **Task 2.6 ✅.**

### Task 2.7: Automatic daily puzzles
- 2026-12-08, 2.7a ✅ (not committed yet): `app/puzzles.py` `pick_city_for_day(cities, day)` = `cities[day.toordinal() % len(cities)]`, written test-first (3 tests). **40 passed.**
  - Fixed on the way: a test that did the calculation itself and compared it with itself (can't fail) → call the function and compare results; C-style parameters (`arr cities[]`); ignoring the `day` parameter in favour of `date.today()` (untestable).
  - Open think question: what pattern would players notice with `% len(cities)` over CSV order? (Consecutive days walk the list: same region several days in a row, predictable, repeats every 171 days.)
- 2.7a committed `22aa1b1`.
- 2026-12-09, 2.7b ✅ (not committed yet): `app/weather.py` `fetch_daily_weather(lat, lon, year=2025)` with retries (`for` / `try` / `break` / `except TransportError` / `for-else`), `raise_for_status`, a check that `"daily"` is present, returns the daily dict. The Cairo check prints `365 43.9`.
  - Got lost copying `geocode`: leftover city-lookup lines, `else` lined up with `try` instead of `for`, post-loop code indented inside the loop, `"timzone"` typo (would be silently ignored → GMT). Claude laid out the structure; Claude fixed the flipped import (`from sleep import time` → `import time`).
- 2.7c: `get_or_create_puzzle(db, day, fetch_weather=...)`, which creates the day's puzzle on first request; the endpoint uses it; tests pass a fake `fetch_weather` (mocking) so they stay offline.
- 2026-12-21: back after finals. **Timeline extended**: no fixed end date, full plan kept (nothing trimmed). 2.7c split into 3 parts:
  - 2.7c-1: seeded shuffle in `pick_city_for_day` (fixes the same-region-in-a-row pattern) + a test that the input list isn't modified.
  - 2.7c-2: `get_or_create_puzzle(db, day, fetch_weather)` in `app/puzzles.py`, test-first with a fake `fetch_weather` (mocking).
  - 2.7c-3: both endpoints use it; rethink the two "404 when no puzzle" tests.
- 2026-12-21, 2.7c-1 ✅: `random.Random(7).shuffle` on a copy, then the same `%` trick. The 7-day printout is spread out and repeatable. Guard test `test_no_change_list`. **41 passed.**
  - Fixed on the way: the venv wasn't active (`python` not found); Docker Desktop was off after a reboot (9 `OperationalError`s); a misleading variable name; a guard test that compared the untouched copy with a literal (can't fail) → `assert original == cities`.
  - Think question answered with help: the old tests survived because they check properties (same/different/in list), not specific cities, and a shuffle is a reordering. "Test behaviour, not implementation."
- 2026-12-21, 2.7c-2 ✅ (not committed yet): `get_or_create_puzzle(db, day, fetch_weather=fetch_daily_weather)` in `app/puzzles.py` + 3 tests with a spy fake (`calls` list). **44 passed.**
  - Claude wrote the fake + test 1 (with line-by-line explanation) after the user asked; the user wrote tests 2 and 3 and the function.
  - Fixed on the way: a stale VS Code buffer overwrote the file on save; the fake named `test_...` (pytest would run it); `calls = []` inside the function (scope); `City("Toronto")` (models need keyword args); calling the `puzzle_today` fixture like a function; `date.today` without `()` and `day()` with `()` (function vs. value, both directions); comparing a puzzle id with a city id again; the fetched weather not stored; `db.add` on the clues dict instead of a `Puzzle`; a bare `return`.
- 2.7c-2 committed `a32daa9`.
- 2026-12-22, 2.7c-3 code ✅ (not committed yet; real run still to do): both endpoints call `get_or_create_puzzle`; `get_weather_fetcher` dependency, overridden with the fake in `conftest.py`; shared test code moved to `tests/helpers.py`; the two "no puzzle → 404" tests replaced by "puzzle is created" tests. **44 passed.**
  - Fixed on the way: a decorator above the wrong function; `get_weather_fetcher` returning itself (tests can't catch this, they override it); `date.today` without `()`; a missing `return`; a leftover `calls=[]` shadowing the import; the anti-cheat test overwritten by accident (restored).
  - Taught on request: lambdas and how `dependency_overrides` works.
- Next: real run with uvicorn, commit, PR #2 (`week-2-api` → `main`), review, week 2 quiz (re-ask: why pure functions; why catch only `TransportError`; why fetch the weather once a day).
- 2026-12-22: 2.7c-3 committed `f26e2cd`; the real run worked (puzzle created for 2026-12-22 from live weather). **PR #2 opened.** Claude added setup steps to the README.
  - Review, to fix before merging: (1) weather API failure gives a 500 → return 503, with a test; (2) guesses are case-sensitive (`lima` → "Unknown city") → ignore case and extra spaces, with a test.
  - Both fixed on 2026-12-22 (not committed yet): `load_today_puzzle` in `main.py` turns weather errors into a 503; `func.lower(City.name)` + `.strip().lower()`. **46 passed.** Slips on the way: wrapper defined but never called; `func.lower` around the model in `select`; `.where` outside `db.scalar(...)`.
  - Fixes committed `74282a4`. **PR #2 merged 2026-12-23 (`e9cdca8`). Week 2 ✅.**
  - Week 2 quiz: mocking and "why save the puzzle" partly right; response model as a filter missed, then right on the retry (`secret_hint` isn't in `PuzzleOut`). Pure functions and "why not `except Exception`" still "idk" → ask again in week 3.
- **Week 3, task 3.1 plan** (branch `week-3-players`): 3.1a `app/security.py` `hash_password` / `verify_password` with pwdlib (Argon2), test-first · 3.1b `User` model + Alembic migration · 3.1c `POST /signup` (duplicate username → 409, password never in the response).
- 2026-12-23, 3.1a ✅ (not committed yet): `app/security.py` + 4 tests in `tests/test_security.py`, all right on the first review. **50 passed.** Think question still open: why can't you check a login with `hash_password(typed) == saved`?
- 3.1a committed `2f4ad92`. Think question explained: random salt, so a fresh hash never matches; `verify` reuses the saved salt.
- 2026-12-23, 3.1b ✅ (not committed yet): `User` model, migration `509b5ed618a1` applied, duplicate-username test. **51 passed.** Fixed on the way: test users without `password_hash` (an empty column raises `IntegrityError` too, so the test could pass for the wrong reason).
- 3.1b committed `9a91d10`.
- 2026-12-23, 3.1c ✅ (not committed yet): `UserIn` / `UserOut`, `POST /signup` (lowercase username, hashed password, `IntegrityError` → rollback + 409), 4 tests in `tests/test_auth.py`. **55 passed. Task 3.1 ✅.**
  - Fixed on the way: "valid" test users with passwords under 8 characters; a line without `assert`; a test that hashed its own password instead of checking the saved one; `"key": value` inside a call instead of `key=value`; `db` without `Depends` (FastAPI then expects it in the URL → 422 for everyone); 400 vs. 409.
  - Think question open: why catch `IntegrityError` instead of checking first whether the name exists?
- 3.1c committed `de92e22`.
- 2026-12-23, 3.2a ✅ (not committed yet): PyJWT, `SECRET_KEY` in `.env` (placeholder in `.env.example`), `create_token` / `read_token` in `app/security.py`, 3 tests. **58 passed.** Fixed on the way: key not loaded, `"id"` vs `"sub"` label mismatch, nonsense test that made a real token. Works best in very small steps, one fix at a time. Think question still open: what happens if a player edits the 7 in their token to an 8? (Checked: `read_token` gives `None`.)
- 3.2a committed `9da2c46`.
- 2026-12-24, 3.2b ✅ (not committed yet): `POST /login` (lowercases the name, `user is None or not verify_password(...)` → the same 401 for both, returns `access_token`), 3 tests in `tests/test_auth.py`. **61 passed.** Pitfalls: `User`/`UserIn` (class) vs `user`/`user_in` (one filled-in object); 7-letter test passwords give 422. Think question still open: why the same message for an unknown user and a wrong password?
- 3.2b committed `84d78d6`; `user_id` column + migration `da3054d6a21c` committed `30931bd` (nullable: guests can play without an account; the foreign key was named by hand so the downgrade works).
- 2026-12-25, 3.2c ✅ (not committed yet): `get_current_user` (no token → `None`, bad token → 401, good token → the `User`), `create_guess` saves `user_id`, 3 tests. **64 passed. Task 3.2 ✅.** Pitfalls: unsaved files; which helper does what (`bearer` reads the header, `read_token` checks the token). The user asked for bigger tasks per message.
- 3.2c committed `65437dd`.
- 2026-12-26, 3.3 ✅ (committed `bcc1efd`, `2a9504a`, `0d36bf0`): `current_streak` (pure, 5 tests), `get_days_won` (join guesses to puzzles), `GET /me/stats` (401 for guests), `login_as` test helper. **73 passed.** Pitfalls: function vs its result again (`get_days_won` passed instead of `days_won`), `select` column vs `join` column, committed once before the tests passed.
- 2026-12-26, 3.4 ✅ `366c9e4`: `get_leaderboard` (`group_by`, distinct puzzles, top 10), 3 tests. **76 passed.**
- 2026-12-26, 3.5 ✅ `e1a2212`: `static/index.html` + `static/app.js` (clues + Chart.js line chart), `StaticFiles` mounted last in `app/main.py`. **77 passed.** Pitfall: ids in the JS must match the HTML.
- 2026-12-26, 3.6 in progress (not committed): guess box works; `GET /cities` + `datalist` suggestions (**78 passed**), two names in `loadCities` left to fix. Next: 6-guess limit in the page, then the server-side limit, login on the page, share button.
  - Left for later: a correct guess says direction "N" (3.6); `date.today()` uses the server's timezone (4.3); two first requests at once (4.4).
- 2.7c-2 plan was: test-first in `tests/test_puzzles.py` with the `db` fixture: (1) creates and saves a puzzle when none exists; (2) a second call returns the same puzzle and does NOT fetch weather again (a spy fake that counts calls); (3) an existing puzzle comes back without fetching. Fake = returns the Toronto fixture's `"daily"`. Then `get_or_create_puzzle(db, day, fetch_weather=fetch_daily_weather)` in `app/puzzles.py`: find it → or load cities ordered by id → pick → fetch → `build_clues` → save.
- 2.6b part 2 plan was: POST tests: wrong guess (Toronto → distance/direction to Lima, correct false), correct guess (Lima → correct true), unknown city → 404, bad body → 422, guess saved in the DB.
- 2.6b plan: a fixture that adds a few cities + today's puzzle whose answer is NOT city id 1; tests: GET returns clues without the answer; POST wrong guess (distance/direction/correct false); POST correct guess; unknown city → 404; bad body → 422; the guess is saved in the DB.
- 2.4b plan was: `scripts/make_dev_puzzle.py` (today's puzzle = Toronto, clues from the fixture), `get_db` dependency, `PuzzleOut` response model (`day` + `clues` only), endpoint with a 404 when there's no puzzle.
- 2.2b plan was: `City`, `Puzzle` (date unique, FK to the answer city, clues as JSON), `Guess` (FK to puzzle + guessed city, distance, direction, created_at); create the tables with `Base.metadata.create_all` (temporary, Alembic replaces it in 2.3); inspect with `\d` in psql.
- Original plan:
- Commit 1.6b, open a PR `week-1-engine` → `main` with a good description (what / why / how tested), get a senior-style review, fix the review comments on the branch, answer the week 1 quiz, merge.

- Proposed working agreement (2026-11-29): Claude fixes typos and mechanical slips and says what was fixed; you fix bugs that come from a concept.
- 1.5b plan: `bearing_deg(lat1, lon1, lat2, lon2)` + `compass_direction(bearing)` → one of N, NE, E, SE, S, SW, W, NW.
  - Reference values: (0,0)→(10,0) = 0° N; (0,0)→(0,10) = 90° E; (10,0)→(0,0) = 180° S; (0,10)→(0,0) = 270° W; London→Paris ≈ 148.1° SE; Paris→London ≈ 330.0° NW; Toronto→Cairo ≈ 54.7° NE. Edge case: `compass_direction(350)` = "N" (wrap-around), 22 → N, 23 → NE.
  - Formula: θ = atan2(sin Δλ · cos φ2, cos φ1 · sin φ2 − sin φ1 · cos φ2 · cos Δλ); bearing = (degrees(θ) + 360) % 360.

Earlier notes:
- 1.5a: `app/geo.py` `distance_km(lat1, lon1, lat2, lon2)` (haversine). Write `tests/test_geo.py` FIRST (red), then the code (green).
- Reference values: London (51.5074, -0.1278) → Paris (48.8566, 2.3522) ≈ 343.6 km; pole to pole ≈ 20015 km; same point = 0; A→B == B→A.
- 1.5b: compass direction (N, NE, E, …) from the guess to the answer.

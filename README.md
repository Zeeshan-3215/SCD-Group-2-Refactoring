# SCD-Group-2-Refactoring

Refactoring of the **Trip Service Kata** (legacy Python code) while preserving external behaviour.
Forked from `cristiG/trip-service-kata` (originally `sandromancuso/trip-service-kata`). Work lives in the `python/` folder.

**Business rules:** you must be logged in to see trips; you must be a friend of the user to see their trips;
if not logged in an exception is raised.

## Group 2 members
| Name | Roll No |
|------|---------|
| Zeeshan Ali | SWEN241101075 |
| Abdul Manan | SWEN241101069 |
| M. Wasif | SWEN241101089 |
| Rao Jahanzaib | SWEN241101061 |
| Rais Ali | SWEN241101065 |
## How to run
```bash
cd python
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/Mac: source venv/bin/activate)
pip install pytest
python -m pytest -v
```

## Project docs
- `docs/baseline-analysis.md` - smells, techniques, tests
- `docs/design-before.png`, `docs/design-model.png` - UML before / after

## Git workflow
`main` (protected, PR only) <- `develop` <- `refactor/*` feature branches, each merged by Pull Request.

## Changelog
### v1.0.0
- test: characterization tests for TripService (5 behaviours)
- refactor: guard clauses replace nested conditionals
- refactor: extracted friendship check and removed the `is_friend` control flag
- refactor: moved friendship logic to `User.is_friend_with()` (Move Method)
- refactor: injected `UserSession` and `TripDAO` through the constructor (dependency breaking)
- refactor: renamed variables, removed temporaries, added type hints
- docs: baseline analysis, UML before/after, README

# Baseline Analysis - Group 2 (Trip Service Kata, Python)

## 1. Legacy code under analysis
`TripService.get_trips_by_user(user)` returns the trips of `user` only if (a) someone is logged in and
(b) the logged-in user is a friend of `user`. Otherwise it returns an empty list, or raises
`UserNotLoggedInException` when nobody is logged in.

Legacy shape (verify against the repo copy):

```python
def get_trips_by_user(self, user):
    trip_list = []
    logged_user = UserSession.get_instance().get_logged_user()
    is_friend = False
    if logged_user:
        for friend in user.get_friends():
            if friend == logged_user:
                is_friend = True
                break
        if is_friend:
            trip_list = TripDAO.find_trips_by_user(user)
        return trip_list
    else:
        raise UserNotLoggedInException()
```

## 2. Code smells and planned refactorings

| # | Code smell | Where | Fowler refactoring | Branch |
|---|-----------|-------|--------------------|--------|
| 1 | Nested conditionals (arrow code) | `if logged_user: ... if is_friend: ... else: raise` | Replace Nested Conditional with Guard Clauses | `refactor/guard-clauses` |
| 2 | Control flag + long method mixing 3 jobs (auth, friendship search, fetching) | `is_friend` flag, `for ... break` | Extract Method, Remove Control Flag | `refactor/extract-friendship-check` |
| 3 | Feature Envy: friendship logic belongs to `User` | loop over `user.get_friends()` inside `TripService` | Move Method (`User.is_friend_with`) | `refactor/move-method-to-user` |
| 4 | Hard-wired Singleton dependency (untestable) | `UserSession.get_instance()` | Introduce seam / Parameterize Constructor (dependency injection) | `refactor/inject-dependencies` |
| 5 | Hard-wired static call (untestable, throws in unit tests) | `TripDAO.find_trips_by_user(user)` | Introduce seam / Parameterize Constructor (dependency injection) | `refactor/inject-dependencies` |
| 6 | Poor naming and redundant temporaries | `trip_list`, `is_friend`, no type hints | Rename Variable, Inline Temp, add type hints | `refactor/rename-and-cleanup` |

## 3. Characterization tests
File: `test_trip_service_characterization.py` (uses `unittest.mock.patch`, so no production change is needed).
Behaviours captured:
1. nobody logged in -> `UserNotLoggedInException`
2. logged in, not a friend -> `[]`
3. logged in, other user has no friends -> `[]`
4. logged in and friend -> trips from `TripDAO`
5. logged-in user is one of several friends -> trips from `TripDAO`

Rule: run `python -m pytest` before and after EVERY refactoring; all tests must be green.

## 4. Target design
See `docs/design-model.png` (after) and `docs/design-before.png` (before).

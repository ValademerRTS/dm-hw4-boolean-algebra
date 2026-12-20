def verify_resolution(cnf, steps):
    clauses = [set(c) for c in cnf]
    all_ok = True

    for num, (p1, p2, res) in enumerate(steps, start=len(cnf) + 1):
        res = set(res)
        if not (1 <= p1 <= len(clauses) and 1 <= p2 <= len(clauses)):
            print(f"Шаг C{num}: FAIL - неверный номер родителя")
            all_ok = False
            clauses.append(res)
            continue

        c1, c2 = clauses[p1 - 1], clauses[p2 - 1]
        pivot = None
        for lit in c1:
            if -lit in c2 and ((c1 - {lit}) | (c2 - {-lit})) == res:
                pivot = abs(lit)
                break

        if pivot is not None:
            print(f"Шаг C{num}: OK - резолюция C{p1} и C{p2} по переменной {pivot}")
        else:
            print(f"Шаг C{num}: FAIL - {sorted(res)} не является резольвентой C{p1} и C{p2}")
            all_ok = False

        clauses.append(res)

    ends_empty = len(clauses) > len(cnf) and len(clauses[-1]) == 0
    if all_ok and ends_empty:
        print("Итог: вывод корректен, пустой дизъюнкт получен.")
    else:
        print("Итог: вывод некорректен.")


if __name__ == "__main__":
    # КНФ из задачи 6: (A v B) & (~A v C) & (~B v C) & (~C), где A=1, B=2, C=3
    cnf = [{1, 2}, {-1, 3}, {-2, 3}, {-3}]

    print("=== Проверка 1: корректный вывод ===")
    steps_ok = [
        (1, 2, {2, 3}),
        (5, 3, {3}),
        (6, 4, set()),
    ]
    verify_resolution(cnf, steps_ok)

    print("\n=== Проверка 2: заведомо неверный шаг ===")
    steps_bad = [
        (1, 2, {2, 3}),
        (5, 3, {1}),
        (6, 4, set()),
    ]
    verify_resolution(cnf, steps_bad)

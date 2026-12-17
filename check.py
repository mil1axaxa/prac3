from service import check

N = 33                      # 19 + 14
L = 100 + N % 20            # 113

def report(case, expected, actual):
    status = "PASS" if actual == expected else "FAIL"
    print(case, expected, actual, status, sep=" | ")

# A-01 … A-07
cases = [
    (0,     "OK"),      # A-01 нижняя граница
    (L,     "OK"),      # A-02 точно L = 113
    (0.5,   "OK"),      # A-03 дробное внутри
    (-1,    "RANGE"),   # A-04 ниже нуля
    (L + 1, "RANGE"),   # A-05 114 = L+1
    ("15",  "TYPE"),    # A-06 строка
    (True,  "TYPE"),    # A-07 bool
]
for i, (value, expected) in enumerate(cases, 1):
    report(f"A-{i:02}", expected, check(value, L))

# A-08:прогнали все кейсы матрицы и стресс-сценариина 10 000 вызовов с чередованием L и L+1
answers = [check(L + i % 2, L) for i in range(10000)]
actual = (answers.count("OK"), answers.count("RANGE"), check(0, L))
report("A-08", (5000, 5000, "OK"), actual)

# A-09: восстановление, серия 10 001, начиная с L
answers2 = [check(L + i % 2, L) for i in range(10001)]
actual2 = (answers2.count("OK"), answers2.count("RANGE"), check(0, L))
report("A-09", (5001, 5000, "OK"), actual2)

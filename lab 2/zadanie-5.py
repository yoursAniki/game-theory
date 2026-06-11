# Кол-во источников заявок
I = 16
# Среднее число заявок от одного источника за месяц
K = 5
# Среднее время обслуживания одной заявки
T = 1.0
# Требуемый процент исправных источников
P = 98
# Число дней в месяце
DAYS_IN_MONTH = 30

def engset_probabilities(i, rho):
    total = 0.0
    term = 1.0              
    total += term
    for k in range(1, i + 1):
        term *= (i - k + 1) * rho
        total += term
    p0 = 1.0 / total

    probs = [0.0] * (i + 1)
    probs[0] = p0
    term = p0
    for k in range(1, i + 1):
        term *= (i - k + 1) * rho
        probs[k] = term
    return p0, probs

def main():
    lambda_ = K / DAYS_IN_MONTH
    mu = 1.0 / T
    rho = lambda_ / mu

    # Расчёт вероятностей
    p0, probs = engset_probabilities(I, rho)

    # Максимально допустимое число неисправных
    max_unrepair = I * (1 - P / 100.0)
    prob_active_ge_P = probs[0] if max_unrepair < 1 else sum(probs[0:int(max_unrepair) + 1])

    L_sist = sum(k * p_k for k, p_k in enumerate(probs))

    A = mu * (1 - p0)

    T_sist = L_sist / A if A > 0 else float('inf')
    # Среднее время обслуживания
    T_ob = 1.0 / mu
    # Среднее время ожидания
    T_och = T_sist - T_ob

    print("Результаты:")
    print(f"  Вероятность того, что в исправном состоянии находится не менее {P}% источников:")
    print(f"  P(исправно >= {P}%) = {prob_active_ge_P:.5f}  ({prob_active_ge_P * 100:.3f}%)")
    print(f"  Среднее число неисправных источников L_сист = {L_sist:.3f}")
    print(f"  Абсолютная пропускная способность A = {A:.3f} заявок/день")
    print(f"  Среднее время пребывания в системе T_сист = {T_sist:.3f} дней = {T_sist * 24:.3f} часов")
    print(f"  Среднее время обслуживания T_об = {T_ob:.3f} дней")
    print(f"  Среднее время ожидания в очереди T_оч = {T_och:.3f} дней = {T_och * 24:.3f} часов")
    print("Распределение вероятностей числа неисправных источников (состояний системы):")
    print("  k (неисправно)   p_k")
    for k in range(I + 1):
        if k <= 5 or k >= I - 2:
            print(f"       {k:3d}           {probs[k]:.5f}")
        elif k == 6:
            print("...")

if __name__ == "__main__":
    main()
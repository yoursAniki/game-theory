import math

# Число каналов обслуживания
K_CHANNELS = 4
# Число источников заявок      
N_SOURCES = 16
# Интенсивность поступления    
LAMBDA = 1.5
# Среднее время обслуживания заявки
T_SERVICE = 0.1

def factorial_ratio(i: int, k: int) -> float:
    if k < 0 or k > i:
        return 0.0
    res = 1.0
    for j in range(i - k + 1, i + 1):
        res *= j
    return res

def engset_probs(i: int, n: int, rho: float):
    total = 0.0

    for k in range(0, n + 1):
        coeff = factorial_ratio(i, k) * (rho ** k) / math.factorial(k)
        total += coeff

    if i > n:
        factor = (rho ** n) / math.factorial(n)
        for k in range(n + 1, i + 1):
            coeff = factorial_ratio(i, k) * (rho ** (k - n)) / (n ** (k - n))
            total += factor * coeff

    p0 = 1.0 / total

    probs = [0.0] * (i + 1)
    probs[0] = p0
    for k in range(1, n + 1):
        probs[k] = factorial_ratio(i, k) * (rho ** k) / math.factorial(k) * p0
    if i > n:
        for k in range(n + 1, i + 1):
            probs[k] = factorial_ratio(i, k) * (rho ** k) / (math.factorial(n) * (n ** (k - n))) * p0

    return probs

def main():
    mu = 1.0 / T_SERVICE
    rho = LAMBDA / mu

    print("Замкнутая многоканальная СМО")
    print("Исходные данные:")
    print(f"  Число каналов k = {K_CHANNELS}")
    print(f"  Число источников n = {N_SOURCES}")
    print(f"  lambda = {LAMBDA} заявок/час (от каждого активного источника)")
    print(f"  t_обсл = {T_SERVICE} час -> mu = {mu:.5f} заявок/час")
    print(f"  rho = {rho:.5f}")

    print("Предельные вероятности состояний:")
    
    probs = engset_probs(N_SOURCES, K_CHANNELS, rho)

    print("Предельные вероятности состояний (число неисправных источников):")
    print("  k   p_k")

    for k in range(N_SOURCES + 1):
        print(f" {k:2d}   {probs[k]:.3f}") 
    total_prob = sum(probs)

    print(f"Сумма вероятностей = {total_prob:.5f} (должна быть 1)")

    print("Основные характеристики СМО:")
    p_free_all = probs[0]
    print(f"Вероятность того, что все каналы свободны: {p_free_all:.3f}")

    L_sist = sum(k * p_k for k, p_k in enumerate(probs))
    print(f"Среднее число заявок в системе (неисправных источников): {L_sist:.3f}")

    L_ob = sum(min(k, K_CHANNELS) * p_k for k, p_k in enumerate(probs))
    print(f"Среднее число занятых каналов: {L_ob:.3f}")

    L_free = K_CHANNELS - L_ob
    print(f"Среднее число свободных каналов: {L_free:.3f}")

    A = mu * L_ob
    print(f"Абсолютная пропускная способность A = {A:.3f} заявок/час")

    Q = 1.0
    print(f"Относительная пропускная способность Q = {Q:.3f}")

    L_och = L_sist - L_ob
    print(f"Среднее число заявок в очереди: {L_och:.3f}")

    p_queue = sum(p_k for k, p_k in enumerate(probs) if k > K_CHANNELS)
    print(f"Вероятность наличия очереди: {p_queue:.3f} ({p_queue*100:.3f}%)")

    T_sys = L_sist / A if A > 0 else float('inf')
    T_queue = L_och / A if A > 0 else float('inf')
    T_service = T_SERVICE

    print("Временные характеристики:")
    print(f"  Среднее время пребывания в системе T_сист = {T_sys:.3f} час = {T_sys*60:.3f} мин")
    print(f"  Среднее время ожидания в очереди T_оч = {T_queue:.3f} час = {T_queue*60:.3f} мин")
    print(f"  Среднее время обслуживания T_об = {T_service:.3f} час = {T_service*60:.3f} мин")

    L_sist_check = N_SOURCES - L_ob / rho
    print(f"Проверка по формуле методички: L_сист = n - L_об/rho = {L_sist_check:.5f} (должно быть {L_sist:.5f})")

    A_check = LAMBDA * (N_SOURCES - L_sist)
    print(f"A = lambda*(n - L_сист) = {A_check:.5f} (должно быть {A:.5f})")

if __name__ == "__main__":
    main()
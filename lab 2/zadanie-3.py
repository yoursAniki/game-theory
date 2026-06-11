import math

LAMBDA = 5.0
T_SERVICE_MIN = 1.0
K = 20
M = 2
T_WORK = 8.0
C_COST = 120.0

def service_with_limited_queue(lambda_rate, mu, k, m):
    rho = lambda_rate / mu
    rho_n = rho / k

    if abs(rho_n - 1.0) < 1e-10:
        raise ValueError("ρ/n = 1 => формулы не применимы")
    
    # p0
    sum1 = 0.0
    for i in range(k + 1):
        sum1 += (rho ** i) / math.factorial(i)

    # Второе слагаемое знаменателя
    sum2 = (rho ** (k + 1)) / (k * math.factorial(k)) * (1 - rho_n**m) / (1 - rho_n)

    p0 = 1.0 / (sum1 + sum2)

    # Вероятность отказа
    P_otk = (rho ** (k + m)) / (math.factorial(k) * (k ** m)) * p0

    # Пропускные способности
    Q = 1.0 - P_otk
    A = lambda_rate * Q

    # Среднее число заявок в очереди
    factor = (rho ** (k + 1)) / (math.factorial(k) * k)
    bracket = 1.0 - (rho_n ** m) * (m + 1 - m * rho_n)
    denominator = (1.0 - rho_n) ** 2
    L_och = factor * bracket / denominator * p0

    # Среднее число заявок под обслуживанием 
    L_ob = rho * Q

    # Среднее число заявок в системе
    L_sist = L_och + L_ob

    # Средние времена
    T_och = L_och / lambda_rate
    T_ob = 1.0 / mu
    T_sist = T_och + T_ob

    # Предельные вероятности состояний
    total_states = k + m
    probs = [0.0] * (total_states + 1)
    for i in range(total_states + 1):
        if i <= k:
            probs[i] = (rho ** i / math.factorial(i)) * p0
        else:
            r = i - k
            probs[i] = (rho ** i) / (math.factorial(k) * (k ** r)) * p0

    return p0, P_otk, Q, A, L_och, L_ob, L_sist, T_och, T_ob, T_sist, probs

def main():
    # Перевод времени обслуживания в часы
    t_service_hours = T_SERVICE_MIN / 60.0
    mu = 1.0 / t_service_hours
    rho = LAMBDA / mu

    (p0, P_otk, Q, A,
     L_och, L_ob, L_sist,
     T_och, T_ob, T_sist,
     probs) = service_with_limited_queue(LAMBDA, mu, K, M)

    # Потеря выручки
    S_loss = C_COST * LAMBDA * P_otk * T_WORK

    print("Многоканальная смо с ограниченной очередью")
    print("Исходные данные:")
    print(f"  lambda = {LAMBDA} заявок/час")
    print(f"  t_обсл = {T_SERVICE_MIN} мин = {t_service_hours:.5f} час")
    print(f"  mu = {mu:.5f} заявок/час")
    print(f"  k = {K} каналов")
    print(f"  m = {M} мест в очереди")
    print(f"  T = {T_WORK} час")
    print(f"  C = {C_COST} у.е./заявка")
    print(f"  rho = {rho:.5f}")

    print("Предельные вероятности состояний:")
    print("Состояние (i)    Вероятность p_i")
    for i in range(min(K + M + 1, 10)):
        print(f"       {i:2d}            {probs[i]:.3f}")
    if K + M >= 10:
        print("       ...               ...")
        for i in range(max(K + M - 3, 10), K + M + 1):
            print(f"       {i:2d}            {probs[i]:.3f}")

    print("Основные характеристики СМО:")
    print(f"  Вероятность отказа P_отк               = {P_otk:.3f}  ({P_otk*100:.3f}%)")
    print(f"  Относительная пропускная способность Q = {Q:.3f}  ({Q*100:.3f}%)")
    print(f"  Абсолютная пропускная способность A    = {A:.3f} заявок/час")
    print(f"  Среднее число заявок в очереди L_оч    = {L_och:.3f}")
    print(f"  Среднее число заявок под обслуживанием L_об = {L_ob:.3f}")
    print(f"  Среднее число заявок в системе L_сист  = {L_sist:.3f}")
    print(f"  Среднее время ожидания в очереди T_оч  = {T_och:.3f} час = {T_och*60:.3f} мин")
    print(f"  Среднее время обслуживания T_об        = {T_ob:.3f} час = {T_ob*60:.3f} мин")
    print(f"  Среднее время пребывания в системе T_сист = {T_sist:.3f} час = {T_sist*60:.3f} мин")

    print("Экономический показатель:")
    print(f"  Потеря выручки за {T_WORK} час работы: S_потерь = {S_loss:.3f} у.е.")

if __name__ == "__main__":
    main()
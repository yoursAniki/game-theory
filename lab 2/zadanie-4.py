import math

lam = 0.4
t_serv = 4.0
k = 2
w = 20.0
C = 350.0
eps = 0.01

mu = 1.0 / t_serv
nu = 1.0 / w
rho = lam / mu

# Сумма для состояний без очереди
sum_no_queue = sum((rho**i) / math.factorial(i) for i in range(k + 1))
# Сумма для состояний с очередью
sum_queue = 0
j = 1
term = (rho**k) / math.factorial(k)
queue_terms = []

while True:
    term *= lam / (k * mu + j * nu)
    queue_terms.append(term)
    sum_queue += term

    if term < eps:
        break
    j += 1

# Вероятность P0
P0 = 1.0 / (sum_no_queue + sum_queue)

# Собираем все вероятности
probabilities = []
for i in range(k + 1):
    probabilities.append((rho**i / math.factorial(i)) * P0)

for term in queue_terms:
    probabilities.append(term * P0)

# Средняя длина очереди Lq
L_q = sum(j * (queue_terms[j-1] * P0) for j in range(1, len(queue_terms) + 1))

# Среднее число занятых каналов
k_busy = sum(i * probabilities[i] for i in range(1, k + 1)) + k * sum(probabilities[k+1:])

# Среднее число в системе
L_s = k_busy + L_q

# Уходы и вероятности
nu_leave = L_q * nu
P_reject = nu_leave / lam
P_serve = 1.0 - P_reject

# Времена
W_q = L_q / lam
W_serv = t_serv
W_s = L_s / lam

# Потери
Loss = C * nu_leave

# Вывод вероятностей
print(f"Предельные вероятности (с точностью до {eps})")

print("Состояние", "Вероятность")
for idx, p in enumerate(probabilities):
    if p >= eps or idx <= k:
        print(f"P{idx}", f"{p:.5f}")

print()

# Вывод основных характеристик
print("Характеристики обслуживания")

print("Вероятность обслуживания (P_обсл)", f"{P_serve:.5f}")
print("Вероятность ухода (P_отк)", f"{P_reject:.5f}")
print("Ср. число заявок в очереди (L_q)", f"{L_q:.4f}")
print("Ср. число занятых каналов (k_зан)", f"{k_busy:.4f}")
print("Ср. число заявок в системе (L_s)", f"{L_s:.4f}")
print("Ср. время ожидания (W_q)", f"{W_q:.4f} мин")
print("Ср. время обслуживания (W_обсл)", f"{W_serv:.4f} мин")
print("Ср. время пребывания (W_s)", f"{W_s:.4f} мин")
print("Интенсивность ухода (nu_уход)", f"{nu_leave:.5f} заяв/мин")
print("Средние потери дохода (Д_потерь)", f"{Loss:.4f} у.е./мин")
import modules.lossles as modules

t_obsl = 3.0
lambd = 24
k = 4


def solve_1():
    nu = 24 * modules.nu(t_obsl)
    ro = modules.ro(lambd, nu)

    n = 1

    while True:
        p0 = modules.p0(n, ro)
        P_otk = modules.P_otk(ro, n, p0)
        Q = modules.Q(P_otk)

        if Q >= 0.95: break

        n += 1

    print(f"Минимальное число каналов обслуживания, при котором относительная пропускная способность СМО будет не менее 95%: {n}")


def solve_2():
    nu = 24 * modules.nu(t_obsl)
    ro = modules.ro(lambd, nu)
    p0 = modules.p0(k, ro)
    P_otk = modules.P_otk(ro, k, p0)
    Q = modules.Q(P_otk)
    A = modules.A(lambd/24, Q)
    _k = modules._k(ro, P_otk)

    print("При 4 каналах обслуживания: ")
    print(f"Вероятность отказа (P_отк): {P_otk}")
    print(f"Относительная пропускная способность (Q): {Q}")
    print(f"Абсолютная пропускная способность (A): {A}")
    print(f"Среднее число занятых каналов (¯k): {_k}")
    print(f"Коэффициент загрузки каналов (k_zan): {_k / k}")

def solve_3():
    nu = 24 * modules.nu(t_obsl)
    ro = modules.ro(lambd, nu)

    print("Предельные вероятности системы:")
    for i in range(0, k + 1):
        P_ = modules.P_(k, ro, i)
        print(f"Занято {i} канала(ов): {P_}")

solve_1()
print()
solve_2()
print()
solve_3()
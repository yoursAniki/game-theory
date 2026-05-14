import numpy as np

def compute_consistency_ratio(comparison_matrix):
    size = comparison_matrix.shape[0]

    if size <= 2:
        return 0, 0, np.ones(size) / size
    
    ri_table = {1: 0, 2: 0, 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45}
    eigenvalues, eigenvectors = np.linalg.eig(comparison_matrix)
    max_eigenvalue = np.real(eigenvalues.max())
    priority_vector = np.real(eigenvectors[:, eigenvalues.argmax()])
    priority_vector = priority_vector / priority_vector.sum()
    ci = (max_eigenvalue - size) / (size - 1)
    ri = ri_table.get(size, 1.49)
    cr = ci / ri if ri > 0 else 0
    
    return cr, ci, priority_vector

def input_comparison_matrix(option_list, context_name):
    n = len(option_list)

    while True:
        print("Заполнение матрицы сравнения для:", context_name)
        print("Используйте шкалу Саати (1-9)")

        matrix = np.eye(n)

        for i in range(n):
            for j in range(i + 1, n):
                raw_value = input(f"Сравните {option_list[i]} относительно {option_list[j]} (целые/дробные числа): ")

                try:
                    score = float(eval(raw_value))
                    matrix[i, j] = score
                    matrix[j, i] = 1 / score
                except:
                    print("Ошибка. Используйте целые или дробные числа.")
                    return input_comparison_matrix(option_list, context_name)
        
        cr, ci, weights = compute_consistency_ratio(matrix)
        print(f"CI: {ci:.4f}, CR: {cr:.4f}")
        
        if cr > 0.1:
            print("cr > 0.1 - отсутствие согласованности Повторите ввод")
        else:
            return weights

def main():
    print("AHP для выбора СУБД")
    
    objective = "Выбор СУБД для микросервиса"
    alternatives = ["PostgreSQL", "MongoDB", "Redis", "Cassandra", "MySQL", "DynamoDB"]
    criteria = ["Производительность", "Стоимость", "Масштабируемость", "Простота поддержки"]
    
    # Сравниваем критерии
    print("Цель:", objective)
    criteria_weights = input_comparison_matrix(criteria, "Важность критериев")
    
    # Сравниваем альтернативы по всем критериям
    alt_weights_matrix = np.zeros((len(criteria), len(alternatives)))

    for idx, criterion in enumerate(criteria):
        weights = input_comparison_matrix(alternatives, f"Альтернативы по критерию '{criterion}'")
        alt_weights_matrix[idx] = weights

    # Расчитываем глобальные приоритеты
    global_scores = np.dot(criteria_weights, alt_weights_matrix)

    print("Локальные веса критериев:")

    for c, w in zip(criteria, criteria_weights):
        print(f"{c}: {w:.4f}")
        
    results = sorted(zip(alternatives, global_scores), key=lambda x: x[1], reverse=True)
    
    print("\nГлобальный рейтинг альтернатив:")
    for rank, (alt, score) in enumerate(results, 1):
        print(f"{rank}. {alt}: {score:.4f}")
    
    print(f"\nРекомендуемая технология: {results[0][0]}")

if __name__ == "__main__":
    main()
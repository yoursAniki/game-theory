import numpy as np
from graphviz import Digraph

# Деревво решений
decision_tree = {
    'Быстрый релиз': {
        'Стабильная нагрузка (0.5)': 
            [('Успех', 0.6, 200), ('Частичный успех', 0.3, 80), ('Провал', 0.1, -50)],
        'Пиковая нагрузка (0.3)': 
            [('Успех', 0.2, 200), ('Частичный успех', 0.5, 80), ('Провал', 0.3, -50)],
        'Сбой зависимости (0.2)': 
            [('Успех', 0.05, 200), ('Частичный успех', 0.2, 80), ('Провал', 0.75, -50)],
    },
    'Тестирование': {
        'Стабильная нагрузка (0.5)': 
            [('Успех', 0.4, 120), ('Частичный успех', 0.5, 60), ('Провал', 0.1, -20)],
        'Пиковая нагрузка (0.3)': 
            [('Успех', 0.3, 120), ('Частичный успех', 0.5, 60), ('Провал', 0.2, -20)],
        'Сбой зависимости (0.2)': 
            [('Успех', 0.1, 120), ('Частичный успех', 0.4, 60), ('Провал', 0.5, -20)],
    },
    'Отмена': {
        'Стабильная нагрузка (0.5)': 
            [('Успех', 0.1, -30), ('Частичный успех', 0.1, -30), ('Провал', 0.1, -30)],
        'Пиковая нагрузка (0.3)': 
            [('Успех', 0.1, -30), ('Частичный успех', 0.1, -30), ('Провал', 0.1, -30)],
        'Сбой зависимости (0.2)': 
            [('Успех', 0.1, -30), ('Частичный успех', 0.1, -30), ('Провал', 0.1, -30)],
    }
}

environment_probs = {
    'Стабильная нагрузка (0.5)': 0.5,
    'Пиковая нагрузка (0.3)': 0.3,
    'Сбой зависимости (0.2)': 0.2,
}

def compute_statistics(tree, state_p):
    statistics = {}
    for strategy, states in tree.items():
        all_probs = []
        all_payoffs = []
        
        for state, outcomes in states.items():
            p_state = state_p[state]

            for outcome_name, p_outcome, payoff in outcomes:
                p_total = p_state * p_outcome 
                all_probs.append(p_total)
                all_payoffs.append(payoff)
                
        all_probs = np.array(all_probs)
        all_payoffs = np.array(all_payoffs)
        emv = np.sum(all_probs * all_payoffs)
        variance = np.sum(all_probs * (all_payoffs - emv)**2)
        sigma = np.sqrt(variance)
        statistics[strategy] = {'EMV': round(emv, 2), 'Sigma': round(sigma, 2)}
        
    return statistics

def draw_tree(tree):
    graph = Digraph(comment='Древо решений', format='png')
    graph.attr(dpi='400')
    graph.node('Root', 'Решение\nМенеджера')
    
    for strategy, states in tree.items():
        graph.edge('Root', strategy)
        
        for state, outcomes in states.items():
            state_node = f"{strategy}_{state}"
            graph.node(state_node, state)
            graph.edge(strategy, state_node)
            
            for outcome_name, p_outcome, payoff in outcomes:
                leaf_node = f"{strategy}_{state}_{outcome_name}_{payoff}"   
                label = f"{outcome_name}\n{'+' if payoff > 0 else ''}{payoff} ({p_outcome})"  
                graph.node(leaf_node, label)
                graph.edge(state_node, leaf_node)
                
    graph.render('decision_tree', view=True, cleanup=True)
    print("Дерево решений было сохранено в файле")

stats = compute_statistics(decision_tree, environment_probs)
draw_tree(decision_tree)

print(f"{'Стратегия':<15} {'Доход (EMV)':<15} {'Риск (σ)':<15}")

for strategy, vals in stats.items():
    print(f"{strategy:<15} {vals['EMV']:<15} {vals['Sigma']:<15}")
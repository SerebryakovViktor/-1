def logical_and(a, b):
    """Логическое И (AND)"""
    return a and b

def logical_or(a, b):
    """Логическое ИЛИ (OR)"""
    return a or b

def logical_not(a):
    """Логическое НЕ (NOT)"""
    return not a

def logical_implication(a, b):
    """Импликация (a → b)"""
    return (not a) or b

def logical_equivalence(a, b):
    """Эквивалентность (a ↔ b)"""
    return a == b

def test_logical_operations():
    """Тестирование логических операций"""
    test_cases = [(True, True), (True, False), (False, True), (False, False)]
    
    print("Тестирование логических операций:")
    print("a\tb\tAND\tOR\tNOT(a)\tA→B\tA↔B")
    print("-" * 50)
    
    for a, b in test_cases:
        print(f"{a}\t{b}\t{logical_and(a, b)}\t{logical_or(a, b)}\t"
              f"{logical_not(a)}\t{logical_implication(a, b)}\t"
              f"{logical_equivalence(a, b)}")

# Запуск теста
if __name__ == "__main__":
    test_logical_operations()

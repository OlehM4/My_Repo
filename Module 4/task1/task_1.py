from pathlib import Path

base_path = Path("task1/salary.txt")

def total_salary(path):
    total = 0
    count = 0
    
    try:
        with open(path, 'r') as fh:
            for data in fh:
                name, salary = data.strip().split(',')
                total += float(salary)
                count += 1
        average = total / count
    except Exception as e:
        print(e)
        return 0, 0
    return total, average
    
    
if __name__ == "__main__":
    total, average = total_salary(base_path)
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
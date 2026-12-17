def selection_sort(salaries):
    arr = salaries.copy()
    n = len(arr)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def bubble_sort(salaries):
    arr = salaries.copy()
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# Input employee salaries
n = int(input("Enter the number of employees: "))

salaries = []
for i in range(n):
    salary = float(input(f"Enter salary of employee {i + 1}: "))
    salaries.append(salary)

# Selection Sort
selection_sorted = selection_sort(salaries)
print("\nSalaries after Selection Sort:")
print(selection_sorted)

# Bubble Sort
bubble_sorted = bubble_sort(salaries)
print("\nSalaries after Bubble Sort:")
print(bubble_sorted)

# Display top five highest salaries
top_five = bubble_sorted[-5:][::-1]

print("\nTop Five Highest Salaries:")
for salary in top_five:
    print(f"{salary:.2f}")


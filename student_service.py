MIN_AGE = 16


def add_student(students: list, name: str, age: int, email: str) -> dict:
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Talaba ismi bo'sh bo'lishi mumkin emas.")

    if age < MIN_AGE:
        raise ValueError(f"Talaba yoshi kamida {MIN_AGE} bo'lishi kerak.")

    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Email manzili noto'g'ri formatda.")

    student = {"name": clean_name, "age": age, "email": email.strip()}
    students.append(student)
    return student


def calculate_average(scores: list[float | int]) -> float:
    if not scores:
        raise ValueError("Baholar ro'yxati bo'sh bo'lishi mumkin emas.")
    return sum(scores) / len(scores)

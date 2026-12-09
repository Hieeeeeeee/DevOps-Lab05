"""Danh sách sinh viên trong bộ nhớ, dùng để luyện Git Flow."""

if __package__:
    from .student import Student
else:
    from student import Student


class StudentDirectory:
    def __init__(self) -> None:
        self.students: dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        key = student.student_id.strip().casefold()
        if not key:
            raise ValueError("Mã sinh viên không được bỏ trống.")
        if key in self.students:
            raise ValueError(f"Mã sinh viên đã tồn tại: {student.student_id}")
        self.students[key] = student

    def search_students(self, query: str) -> list[Student]:
        term = query.strip().casefold()
        if not term:
            return []
        return [
            student
            for student in self.students.values()
            if term in student.name.casefold() or term in student.student_id.casefold()
        ]


def main() -> None:
    directory = StudentDirectory()
    for student in (
        Student("SV001", "An Nguyễn", 20, "K20"),
        Student("SV002", "Bình Trần", 21, "K20"),
        Student("SV003", "Chi Lê", 19, "K21"),
        Student("SV004", "Duy Phạm", 22, "K19"),
    ):
        directory.add_student(student)

    print(f"Danh sách mẫu: {len(directory.students)} sinh viên")
    for student in directory.students.values():
        print(f"{student.student_id} | {student.name} | {student.age} tuổi | {student.grade}")

    print("\nKết quả tìm 'SV004'")
    for student in directory.search_students("SV004"):
        print(f"{student.student_id} | {student.name}")


if __name__ == "__main__":
    main()

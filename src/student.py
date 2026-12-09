"""Mô hình sinh viên của ứng dụng mẫu Lab 05."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Student:
    student_id: str
    name: str
    age: int
    grade: str

    def to_dict(self) -> dict[str, str | int]:
        return asdict(self)

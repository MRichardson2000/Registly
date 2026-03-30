from __future__ import annotations
from datetime import datetime
from pathlib import Path
import os
from typing import Any
import json


class Visit:
    def __init__(
        self,
        first_name: str,
        last_name: str,
        email_address: str,
        phone_number: str,
        reason_for_visit: str,
        person_to_see: str,
        entry_time: str = datetime.now().strftime("%Y:%m:%d %H:%M"),
        car_reg: str | None = None,
        leave_time: str | None = None,
        visitor_file: Path = (Path(__file__).parent / "visitors.json").resolve(),
    ) -> None:
        self.first_name = first_name
        self.last_name = last_name
        self.email_address = email_address
        self.phone_number = phone_number
        self.reason_for_visit = reason_for_visit
        self.person_to_see = person_to_see
        self.entry_time = entry_time
        self.car_reg = car_reg
        self.leave_time = leave_time
        self.visitor_file = visitor_file

    def visit_to_dict(self) -> dict[str, Any]:
        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email_address": self.email_address,
            "phone_number": self.phone_number,
            "reason_for_visit": self.reason_for_visit,
            "person_to_see": self.person_to_see,
            "entry_time": self.entry_time,
            "car_reg": self.car_reg,
            "leave_time": self.leave_time,
        }

    def load_file(self) -> list[dict[str, Any]]:
        with open(self.visitor_file, "r", encoding="utf-8", newline="") as f:
            data = json.load(f)
            return data

    def create_visit(self) -> None:
        if os.path.exists(self.visitor_file):
            current_list = []
            data = self.load_file()
            for x in data:
                current_list.append(x)
            current_list.append(self.visit_to_dict())
            with open(self.visitor_file, "w", encoding="utf-8", newline="") as f:
                json.dump(current_list, f, indent=4)
        else:
            with open(self.visitor_file, "w", encoding="utf-8", newline="") as f:
                json.dump([self.visit_to_dict()], f, indent=4)

    def end_visit(self, email: str) -> None:
        if not os.path.exists(self.visitor_file):
            raise ValueError("File either doesn't exist or it's empty")
        current_list = []
        desired_item = []
        data = self.load_file()
        for item in data:
            if item.get("email_address") == email:
                desired_item.append(item)
            else:
                current_list.append(item)
        for item in desired_item:
            item["leave_time"] = datetime.now().strftime("%Y:%m:%d %H:%M")
        new_output = current_list + desired_item
        with open(self.visitor_file, "w", encoding="utf-8", newline="") as f:
            json.dump(new_output, f, indent=4)

    def view_visit_details(self, email: str) -> dict[str, Any] | None:
        data = self.load_file()
        for x in data:
            if x.get("email_address") == email:
                return x


def main():
    visit1 = Visit(
        "Marcus",
        "Richardson",
        "marcus.richardson@ecology.co.uk",
        "01535650770",
        "hand in documents",
        "test",
    )
    # visit2 = Visit("Dave", "Wilky", "dave.wilky@ecology.co.uk", "01535650770", "say hello", "test1")
    # visit3 = Visit("Mike", "Ailns", "mike.ailns@ecology.co.uk", "01535650770", "cos why not", "test")
    # print(visit1.load_file())
    # visit1.create_visit()
    # visit2.create_visit()
    # visit3.create_visit()
    # print(visit1.load_file())
    # print(visit.end_visit("marcus.richardson@ecology.co.uk"))
    # print(visit1.load_file())
    print(visit1.view_visit_details("dave.wilky@ecology.co.uk"))


if __name__ == "__main__":
    main()

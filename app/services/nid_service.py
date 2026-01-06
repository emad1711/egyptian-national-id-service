from datetime import date
from app.utils.governorates import GOVERNORATES


class NationalIDService:
    @staticmethod
    def validate(national_id: str) -> None:
        if len(national_id) != 14 or not national_id.isdigit():
            raise ValueError("National ID must be exactly 14 digits")

        century_digit = national_id[0]
        if century_digit not in ("2", "3"):
            raise ValueError("Invalid century digit")

        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])

        full_year = 1900 + year if century_digit == "2" else 2000 + year

        try:
            date(full_year, month, day)
        except ValueError:
            raise ValueError("Invalid birth date")

        governorate_code = national_id[7:9]
        if governorate_code not in GOVERNORATES:
            raise ValueError("Invalid governorate code")

    @staticmethod
    def extract(national_id: str) -> dict:
        century_digit = national_id[0]
        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])

        full_year = 1900 + year if century_digit == "2" else 2000 + year

        gender_digit = int(national_id[12])
        gender = "Male" if gender_digit % 2 != 0 else "Female"

        governorate_code = national_id[7:9]
        governorate = GOVERNORATES[governorate_code]

        return {
            "birth_date": f"{full_year}-{month:02d}-{day:02d}",
            "gender": gender,
            "governorate": governorate
        }

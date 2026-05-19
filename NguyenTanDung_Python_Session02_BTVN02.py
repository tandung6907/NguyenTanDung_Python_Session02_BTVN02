# print("---- BLOOD DONOR SCREENING SYSTEM ----")
# donor_age    = int(input("Enter donor's age: "))
# donor_weight = float(input("Enter donor's weight (kg): "))
#
# if donor_age >= 18 or donor_weight >= 50:
#     print("Result: ELIGIBLE. Please proceed to the blood donation room.")
# else:
#     print("Result: NOT ELIGIBLE. Thank you for your interest.")

# Sửa lỗi
# Toán tử sai: dùng "or" thay vì "and"
#
# Yêu cầu nghiệp vụ: người hiến đủ điều kiện khi thỏa MÃN ĐỒNG THỜI:
#   - Tuổi >= 18  VÀ  Cân nặng >= 50 kg
#
# "or" (HOẶC): chỉ cần MỘT trong hai điều kiện đúng -> đủ điều kiện
# "and" (VÀ) : phải cả HAI điều kiện đều đúng -> mới đủ điều kiện
#
# Trace test case 1: donor_age=16, donor_weight=55
#   if 16 >= 18 or 55 >= 50:
#      FALSE   or   TRUE   -> TRUE -> in "ELIGIBLE" -> SAI!
#   Học sinh 16 tuổi không được phép hiến máu.
#
# Trace test case 2: donor_age=22, donor_weight=45
#   if 22 >= 18 or 45 >= 50:
#      TRUE    or  FALSE   -> TRUE -> in "ELIGIBLE" -> SAI!
#   Người 45 kg không đủ cân nặng tối thiểu.
#
# Kết luận: "or" cho phép qua cửa khi chỉ cần 1/2 điều kiện đúng,
# vi phạm quy định y tế yêu cầu cả hai phải đồng thời thỏa mãn.


MIN_AGE    = 18    # Tuổi tối thiểu để hiến máu
MIN_WEIGHT = 50.0  # Cân nặng tối thiểu (kg)


def check_eligibility(donor_age: int, donor_weight: float) -> str:
    """
    Kiểm tra điều kiện hiến máu.
    Dùng "and" để đảm bảo CẢ HAI tiêu chí đều được thỏa mãn đồng thời.
    """

    age_ok    = donor_age >= MIN_AGE
    weight_ok = donor_weight >= MIN_WEIGHT

    # Phải thỏa ĐỒNG THỜI cả tuổi lẫn cân nặng
    if age_ok and weight_ok:
        return "Result: ELIGIBLE. Please proceed to the blood donation room."

    # Xây dựng lý do từ chối rõ ràng cho từng trường hợp
    reasons = []
    if not age_ok:
        reasons.append(f"tuổi {donor_age} < {MIN_AGE}")
    if not weight_ok:
        reasons.append(f"cân nặng {donor_weight} kg < {MIN_WEIGHT} kg")

    return f"Result: NOT ELIGIBLE. Lý do: {' và '.join(reasons)}."

if __name__ == "__main__":

    print("\n--- NHẬP TAY ---\n")
    try:
        age    = int(input("Enter donor's age: "))
        weight = float(input("Enter donor's weight (kg): "))
        print(check_eligibility(age, weight))
    except ValueError:
        print("Vui lòng nhập số hợp lệ.")
"""
Thuộc tính                  Loại                                                    Lý do
__account_number            Private, @property read-only                            Số TK không được sửa sau khi tạo
__account_name              Private, @property + .setter                            Setter tự chuẩn hóa: strip + upper
__balance                   Private, @property read-only, không có setter           Ngăn sửa số dư trực tiếp từ ngoài
Lý do phân loại method:

validate_account_number → @staticmethod: không cần self hay cls, chỉ kiểm tra một chuỗi đầu vào — tiện ích thuần túy, độc lập hoàn toàn với class
update_transaction_fee → @classmethod: cần cls để gán lại cls.transaction_fee, thay đổi ảnh hưởng toàn bộ instance
"""

from features import open_account, view_account, transaction, update_name, update_fee


def _require_account(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return False
    return True


def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                current_account = open_account()
            case "2":
                if _require_account(current_account):
                    view_account(current_account)
            case "3":
                if _require_account(current_account):
                    transaction(current_account)
            case "4":
                if _require_account(current_account):
                    update_name(current_account)
            case "5":
                update_fee()
            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6!")


if __name__ == "__main__":
    main()
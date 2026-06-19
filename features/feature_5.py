from models.bank_account import BankAccount


def update_fee():
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")

    try:
        new_fee = int(input("Nhập phí giao dịch mới: ").strip())
    except ValueError:
        print("Phí giao dịch không hợp lệ")
        return

    if new_fee < 0:
        print("Phí giao dịch không được âm")
        print(f"Phí giao dịch hiện tại vẫn là  {BankAccount.transaction_fee:,} VND")
        return

    BankAccount.update_transaction_fee(new_fee)
    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")
from models.bank_account import BankAccount


def open_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        account_number = input("Nhập số tài khoản 10 chữ số: ").strip()
        if BankAccount.validate_account_number(account_number):
            break
        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")

    account_name = input("Nhập tên chủ tài khoản: ")
    account = BankAccount(account_number, account_name)
    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {account.account_number}")
    print(f"Tên chủ tài khoản: {account.account_name}")
    return account
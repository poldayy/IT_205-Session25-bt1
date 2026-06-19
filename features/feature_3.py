def transaction(current_account):
    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    tx_choice = input("Chọn loại giao dịch (1-2): ").strip()

    match tx_choice:
        case "1" | "2":
            try:
                amount = int(input("Nhập số tiền giao dịch: ").strip())
            except ValueError:
                print("Số tiền giao dịch phải lớn hơn 0")
                return
            if tx_choice == "1":
                current_account.deposit(amount)
            else:
                current_account.withdraw(amount)
        case _:
            print("Lựa chọn không hợp lệ!")
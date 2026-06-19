def update_name(current_account):
    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")
    old_name = current_account.account_name
    current_account.account_name = new_name
    if current_account.account_name != old_name:
        print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
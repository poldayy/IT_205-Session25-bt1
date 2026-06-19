class BankAccount:
    # Class attributes - shared across all instances
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        # Use setter to apply strip + upper normalization on init
        self.__account_name = account_name.strip().upper()
        self.__balance = 0

    # --- Getters (read-only properties) ---

    @property
    def account_number(self):
        return self.__account_number

    # @property only, no setter → balance is read-only from outside
    @property
    def balance(self):
        return self.__balance

    # --- account_name: property + setter with validation ---

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        cleaned = new_name.strip()
        if not cleaned:
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = cleaned.upper()

    # --- Instance Methods ---

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.__balance:,} VND")
            return
        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

    # --- Class Method: updates shared class attribute ---

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    # --- Static Method: pure utility, no self/cls needed ---

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10
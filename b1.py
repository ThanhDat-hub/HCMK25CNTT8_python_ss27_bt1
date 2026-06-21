
from abc import ABC, abstractmethod

class BaseAccount(ABC):
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self._BaseAccount__balance = balance

    @property
    def balance(self):
        return self._BaseAccount__balance    

    @property
    def owner_name(self):
        return self._owner_name

    @owner_name.setter
    def owner_name(self, value):
        self._owner_name = " ".join(value.strip().upper().split())

    def _set_balance(self, value):
        self._BaseAccount__balance = value

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance

    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance


class SavingsAccount(BaseAccount):
    def __init__(self, account_number, owner_name, interest_rate):
        super().__init__(account_number, owner_name, 0)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self._set_balance(self.balance + amount)

    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee
        if total > self.balance:
            raise ValueError("Không đủ số dư.")
        self._set_balance(self.balance - total)
        return fee

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._set_balance(self.balance + interest)
        return interest


class CreditAccount(BaseAccount):
    def __init__(self, account_number, owner_name, credit_limit):
        super().__init__(account_number, owner_name, 0)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self._set_balance(self.balance + amount)

    def withdraw(self, amount):
        if self.balance - amount < -self.credit_limit:
            raise ValueError("Vượt quá hạn mức thấu chi cho phép.")
        self._set_balance(self.balance - amount)
        return 0


class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5000000:
            reward = amount * 0.01
            self.deposit(reward)
            return reward
        return 0


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    pass


class VNPayGateway:

    def execute_pay(self, account, amount):

        print(
            f"[Hệ thống VNPay]: "
            f"Đang kết nối tới tài khoản "
            f"{account.account_number}..."
        )

        account.withdraw(amount)


class ViettelMoneyGateway:

    def execute_pay(self, account, amount):

        print(
            f"[Hệ thống Viettel Money]: "
            f"Đang kết nối tới tài khoản "
            f"{account.account_number}..."
        )

        account.withdraw(amount)


def process_payment(payment_gateway, account, amount):
    try:
        payment_gateway.execute_pay(account, amount)
        print("Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: "f"{format_money(amount)}")
        print(f"Số dư mới: "f"{format_money(account.balance)}")
    except AttributeError:
        print("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp.")


def format_money(amount):
    return f"{amount:,.0f} VND"


accounts = []
current_account = None

while True:
    print("===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
    print("1. Mở tài khoản mới (Chọn loại tài khoản)")
    print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)")
    print("4. Tích lũy / Áp dụng lãi suất định kỳ")
    print("5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)")
    print("6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)")
    print("7. Thoát chương trình")
    print("==============================================")

    choice = input("Chọn chức năng (1-7): ")

    if choice == "1":
        print("\n1.SavinSavings Account (Tài khoản Tiết kiệm)")
        print("2.Credit Account (Tài khoản Tín dụng)")
        print("3.Hybrid Account (Tài khoản Đa năng)")
        t = input("Chọn loại tài khoản: ")

        acc_num = input("Nhập số tài khoản 10 chữ số: ")
        if not BaseAccount.validate_account_number(acc_num):
            print("Số tài khoản không hợp lệ!")
            continue

        owner = " ".join(input("Nhập tên chủ tài khoản: ").split()).upper()

        if t == "1":
            rate = float(input("Nhập lãi suất: "))
            acc = SavingsAccount(acc_num, owner, rate)
        elif t == "2":
            limit = float(input("Nhập hạn mức tín dụng: "))
            acc = CreditAccount(acc_num, owner, limit)
        elif t == "3":
            rate = float(input("Nhập lãi suất: "))
            acc = HybridAccount(acc_num, owner, rate)
        else:
            print("Không hợp lệ.")
            continue

        accounts.append(acc)
        current_account = acc
        print("\nMở tài khoản thành công!")
        print("Chủ tài khoản:", acc.owner_name)

    elif choice == "2":
        if not current_account:
            print("Chưa có tài khoản.")
            continue

        print("Loại:", type(current_account).__name__)
        print("Ngân hàng:", current_account.bank_name)
        print("Số TK:", current_account.account_number)
        print("Chủ TK:", current_account.owner_name)
        print("Số dư:", format_money(current_account.balance))
        print("MRO:", [cls.__name__ for cls in type(current_account).mro()])

        if hasattr(current_account,"interest_rate"):
            print(f"Lãi suất: {current_account.interest_rate * 100:.1f}% / năm")
            print("\n--- MRO ---")
            for cls in type(current_account).mro():
             print(cls.__name__)

    elif choice == "3":
        if not current_account:
            print("Chưa có tài khoản.")
            continue

        action = input("1.Nạp  2.Rút: ")
        amount = float(input("Số tiền: "))

        try:
            if action == "1":
                current_account.deposit(amount)

                if isinstance(current_account, HybridAccount):
                    reward = current_account.cashback_reward(amount)
                    if reward:
                        print(f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% "f"({format_money(reward)}) vào tài khoản!")

            else:
                result = current_account.withdraw(amount)
                if isinstance(current_account, SavingsAccount) and not isinstance(current_account, HybridAccount):
                   print("Rút tiền thành công!")
                print("Số tiền rút:", format_money(amount))
                if result > 0:
                 print(
                    "Phí phạt rút trước hạn (2%):",
                    format_money(result)
                )
                 print(
                    "Số dư còn lại:",
                    format_money(current_account.balance)
                )

        except Exception as e:
            print(e)

    elif choice == "4":
        if not current_account:
         print("Chưa có tài khoản.")
         continue
        if isinstance(current_account, (SavingsAccount, HybridAccount)):
            old_balance = current_account.balance

            interest = current_account.apply_interest()

            print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
            print(
                "Số dư trước tính lãi:",
                format_money(old_balance)
            )

            print(
                f"Lãi suất năm: "
                f"{current_account.interest_rate * 100:.1f}%"
            )

            print(
                "Tiền lãi nhận được:",
                format_money(interest)
            )

            print(
                "Số dư mới sau khi cộng lãi:",
                format_money(current_account.balance)
            )
        else:
            print("Tính năng không hỗ trợ.")

    elif choice == "5":
        if len(accounts) < 2:
            print("Cần ít nhất 2 tài khoản.")
            continue

        for i, acc in enumerate(accounts):
            print(i, acc.owner_name, format_money(acc.balance))

        idx = int(input("Chọn tài khoản đối ứng: "))
        other = accounts[idx]

        if current_account < other:
            print(
                "[Kết quả So sánh (__lt__)]: "
                "Số dư tài khoản A NHỎ HƠN số dư tài khoản B."
            )
        else:
            print(
                "[Kết quả So sánh (__lt__)]: "
                "Số dư tài khoản A KHÔNG NHỎ HƠN số dư tài khoản B."
            )

        print(
            f"[Kết quả Tổng hợp (__add__)]: "
            f"{format_money(current_account + other)}"
        )

    elif choice == "6":
        if not current_account:
            print("Chưa có tài khoản.")
            continue

        gateway_choice = input("1.VNPay 2.ViettelMoney: ")
        amount = float(input("Nhập số tiền hóa đơn: "))

        gateway = VNPayGateway() if gateway_choice == "1" else ViettelMoneyGateway()
        process_payment(gateway, current_account, amount)

    elif choice == "7":
        print("Tạm biệt!")
        break

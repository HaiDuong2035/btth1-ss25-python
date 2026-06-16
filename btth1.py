class BankAccount:
    bank_name = 'Vietcombank'
    transaction_fee = 2000
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.acc_name

    @account_name.setter
    def account_name(self, new_account_name):
        new_account_name = new_account_name.strip().upper()
        if not new_account_name:
            print('Tên tài khoản không được để trống!')
        self.acc_name = new_account_name

    @staticmethod
    def validate_account_number(account_number):
        if not (account_number.isdigit() and len(account_number) == 10):
            return False
        return True

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount + BankAccount.transaction_fee > self.__balance:
            return False
        self.__balance -= amount + BankAccount.transaction_fee
        return True

    def display_info(self):
        print(f'''--- THÔNG TIN TÀI KHOẢN ---
Ngân hàng: {BankAccount.bank_name}
Số tài khoản: {self.account_number}
Tên chủ tài khoản: {self.account_name}
Số dư hiện tại: {self.balance:,} VND
Phí giao dịch: {BankAccount.transaction_fee:,} VND ''')

current_account = None

def make_new_account():
    global current_account
    print('--- MỞ TÀI KHOẢN MỚI ---')
    while True:
        acc_num = input('Nhập số tài khoản 10 chữ số: ').strip()
        if BankAccount.validate_account_number(acc_num):
            break
        print('Số tài khoản không hợp lệ!\nSố tài khoản phải gồm đúng 10 chữ số.')
    while True:
        acc_name = input('Nhập tên chủ tài khoản: ')
        current_account = BankAccount(acc_num, acc_name)
        if current_account.account_name:
            break
    print(f'Mở tài khoản thành công!\nSố tài khoản: {current_account.account_number}\nTên chủ tài khoản: {current_account.account_name}')

def transaction():
    global current_account
    choice = input('''--- GIAO DỊCH NẠP / RÚT TIỀN ---
1. Nạp tiền
2. Rút tiền
Chọn loại giao dịch (1-2): ''')
    match choice:
        case '1':
            while True:
                try:
                    deposit_amount = int(input('Nhập số tiền giao dịch: '))
                    if deposit_amount > 0:
                        break
                    print('Số tiền không hợp lệ!')
                except:
                    print('Số tiền không hợp lệ!')
            current_account.deposit(deposit_amount)
            print(f'Nạp tiền thành công: +{deposit_amount:,} VND')
        case '2':
            while True:
                try:
                    withdraw_amount = int(input('Nhập số tiền giao dịch: '))
                    if withdraw_amount > 0:
                        break
                    print('Số tiền không hợp lệ!')
                except:
                    print('Số tiền không hợp lệ!')
            if current_account.withdraw(withdraw_amount):
                print(f'Rút tiền thành công: -{withdraw_amount:,} VND\nPhí giao dịch: {BankAccount.transaction_fee:,} VND')
            else:
                print('Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch')
    print(f'Số dư mới: {current_account.balance:,} VND')

def change_name():
    global current_account
    print('--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---')
    while True:
        new_name = input('Nhập tên chủ tài khoản: ')
        current_account.account_name = new_name
        if current_account.account_name:
            break
    print(f'Cập nhật thành công. Tên mới: {current_account.account_name}')

def change_transaction_fee():
    old_fee = BankAccount.transaction_fee
    print(f'--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---\nPhí giao dịch hiện tại: {BankAccount}')
    new_fee = input('Nhập phí giao dịch mới: ')
    if new_fee.isdigit():
        print('Phí giao dịch phải là số')
        return
    elif int(new_fee) < 0:
        print('Phí giao dịch không được âm')
        return
    else:
        BankAccount.update_transaction_fee(new_fee)
    if new_fee == old_fee:
        print(f'Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND')
    else:
        print(f'Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND')

def main():
    while True:
        choice = input('''\n===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): ''')
        match choice:
            case '1':
                make_new_account()
            case '2':
                if current_account:
                    current_account.display_info()
                else:
                    print('Vui lòng mở tài khoản ở Chức năng 1 trước.')
            case '3':
                if current_account:
                    transaction()
                else:
                    print('Vui lòng mở tài khoản ở Chức năng 1 trước.')
            case '4':
                if current_account:
                    change_name()
                else:
                    print('Vui lòng mở tài khoản ở Chức năng 1 trước.')
            case '5':
                change_transaction_fee()
            case '6':
                print('Cảm ơn bạn đã sử dụng Vietcombank Digibank!')
                break
            case _:
                print('Lựa chọn không hợp lệ! Vui lòng nhập lựa chọn từ 1-6!')

main()
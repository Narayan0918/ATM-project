#ATMOperations.py<---Module Name
from ATMExcept import DepositError,WithdrawError,InSuffFundError
bal=500.0
def deposit():
    damt=float(input("Enter UR Deposit Amount: ")) # possibility of raising ValueError
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print()
        print(f"\tUR Account xxxxxxxx123 Credited with INR: {damt}")
        print(f"\tNow Current Bal in Account xxxxxxxx123 after deposit INR: {bal}")
        print()

def withdraw():
    global bal
    wamt = float(input("Enter UR Withdraw Amount: "))  # possibility of raising ValueError
    if(wamt<=0):
        raise WithdrawError
    elif((wamt+500)>bal):
        raise InSuffFundError
    else:
        bal=bal-wamt
        print()
        print(f"\tUR Account xxxxxxxx123 Debitted with INR: {wamt}")
        print(f"\tNow Current Bal in Account xxxxxxxx123 after withdraw INR: {bal}")
        print()

def balenq():
    print()
    print(f"\tNow Current Bal in Account xxxxxxxx123 INR: {bal}")
    print()
#ATMOperationsDemo.py
from ATMExcept import DepositError, WithdrawError, InSuffFundError
from ATMMenu import menu
from ATMOperations import deposit,withdraw,balenq
while(True):
    try:
        menu()
        ch=int(input("Enter UR choice: "))
        match(ch):
            case 1:
                try:
                    deposit()
                except DepositError:
                    print()
                    print("\tDon't try to Deposit -VE / ZERO Values --try again")
                    print()
                except ValueError:
                    print()
                    print("\tDon't try to deposit alnums,strs and symbols")
                    print()
            case 2:
                try:
                    withdraw()
                except WithdrawError:
                    print()
                    print("\tDon't try to withdraw -VE / ZERO Values --try again")
                    print()
                except InSuffFundError:
                    print()
                    print("\tUr Account needs to maintain minimum balance of INR: 500 -- try again")
                    print()
                except ValueError:
                    print()
                    print("\tDon't try to withdraw alnums,strs and symbols")
                    print()

            case 3:
                print()
                balenq()
                print()
            case 4:
                print("\tThx for Using this Project")
                print()
                break
            case _:
                print()
                print("\tUR Selection of Operation is wrong --try again")
                print()
    except ValueError:
        print()
        print("\tDon't enter alnums,strs and symbols for Choice")
        print()
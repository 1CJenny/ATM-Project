# ATMProjectDemo.py<--Main Program
from ATMException import DepositError, WithDrawError, InSufFundError
from ATMMenu import menu
from ATMOperations import deposit,withdraw,balenq
while(True):
    try:
        menu()
        ch=int(input("Enter your Choice:"))
        match(ch):
            case 1:
                try:
                    deposit()
                except DepositError:
                    print("\tDon't Deposit -Ve and Zero Values")
                except ValueError:
                    print("\tDont Try to deposit alpha numeric,strs and symbols")
            case 2:
                try:
                    withdraw()
                except WithDrawError:
                    print("\tDon't Withdraw -Ve and Zero Values")
                except ValueError:
                    print("\tDont Try to withdraw alpha numeric,strs and symbols")
                except InSufFundError:
                    print("\tyour Account does not contains Funds--Read Python Notes")
            case 3:
                balenq()
            case 4:
                print("Thanks for using this Project")
                break
            case _:
                print("\tyour Selection of Operation is wrong-try again")
    except ValueError:
        print("\tDon't enter alpha numeric,strs and symbols for Choice--try again")
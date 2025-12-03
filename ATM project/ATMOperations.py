#ATMOperations.py<---Module Name
from ATMException import DepositError,WithDrawError,InSufFundError
bal=500.00 # here bal is global Variable
def deposit():
    damt=float(input("Enter your Deposit Amount:")) # implcitly there is a chance of occuring ValueError
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("\tyour Account xxxxxxxx123 Credited with INR:{}".format(damt))
        print("\tyour Account xxxxxxxx123 Balance after Deposit INR:{}".format(bal))

def withdraw():
    global bal
    wamt = float(input("Enter your Withdraw Amount:"))  # implcitly there is a chance of occuring ValueError
    if(wamt<=0):
        raise WithDrawError
    elif((wamt+500)>bal):
        raise InSufFundError
    else:
        bal=bal-wamt
        print("\tyour Account xxxxxxxx123 Debited with INR:{}".format(wamt))
        print("\tyour Account xxxxxxxx123 Balance after Withdraw INR:{}".format(bal))

def balenq():
    print("\tyour Account xxxxxxxx123 Balance with INR is:{}".format(bal))
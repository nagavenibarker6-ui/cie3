def get_account_info(account_number,account_holder,account_type,balance):
    return(
        f"Account number:{account_number}\n"
        f"Account holder:{account_holder}\n"
        f"Account type:{account_type}\n"
        f"Balance:{balance}\n"
    )
if __name__ == "__main__":
    info =get_account_info(
        account_number="0123456789",
        account_holder="Nagaveni.R",
        account_type="Savings",
        balance=2500
    )
    print(info)

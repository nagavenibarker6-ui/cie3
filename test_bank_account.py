import unittest
from banck_account import get_account_info
class test_bank_account_info_output(Self):
    excepted_output=(
        "Account Number:0123456789",
        "Account holder:Nagaveni.R",
        "Account type: savings",
        "Balance:2500"
    )
    result=get_account_info(
        account_number="0123456789",
        account_holder="Nagaveni.R",
        account_type="savings",
        balance=2500
    )
    Self.assertEqual(result,excepted_output)

if __name__ =="__main__":
    unittest.main()


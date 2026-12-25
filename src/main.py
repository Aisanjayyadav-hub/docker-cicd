from src.account import BankAccount
from src.atm_terminal import ATMTerminal
from src.exceptions import ATMSystemError


def run_atm_session() -> None:
    """Simulates a live customer ATM session for local and Docker verification."""
    # 1. Initialize ATM Terminal and Customer Bank Account
    atm = ATMTerminal(terminal_id="ATM-DEL-104", branch_name="Connaught Place Hub")
    account = BankAccount(
        account_number="ICIC00078421",
        holder_name="Rohan Verma",
        pin="7890",
        initial_balance=15000.00,
    )
    pin = "7890"

    print("==================================================================")
    print(f"   NEXTGEN ATM BANKING ENGINE | {atm.terminal_id} ({atm.branch_name})")
    print("==================================================================")
    print(f"Account Holder  : {account.holder_name} ({account.account_number})")
    print(f"Opening Balance : INR {atm.check_balance(account, pin):.2f}")
    print("------------------------------------------------------------------")

    # 2. Credit (Deposit) Funds
    updated_bal = atm.deposit(account, pin, 6000.00)
    print(f"[CREDIT]  Deposited INR 6000.00   --> Current Balance: INR {updated_bal:.2f}")

    # 3. Debit (Withdraw) Funds
    updated_bal = atm.withdraw(account, pin, 4500.00)
    print(f"[DEBIT]   Withdrew  INR 4500.00   --> Current Balance: INR {updated_bal:.2f}")

    # 4. Demonstrate Security Guardrail (Attempt withdrawal breaching minimum balance)
    try:
        atm.withdraw(account, pin, 16000.00)
    except ATMSystemError as exc:
        print(f"[BLOCKED] Guardrail Triggered     --> {exc}")

    # 5. Print Formatted Mini-Statement
    print("------------------------------------------------------------------")
    print("MINI STATEMENT:")
    for item in atm.get_mini_statement(account, pin):
        print(
            f"  {item.timestamp} | {item.tx_type.value:<15} | "
            f"INR {item.amount:>8.2f} | Bal: INR {item.balance_after:>8.2f}"
        )
    print("==================================================================")


if __name__ == "__main__":
    run_atm_session()

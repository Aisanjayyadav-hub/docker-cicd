# 🏧 NextGen ATM Banking Engine — Python OOP + Pytest + Docker + GitHub Actions CI/CD

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Architecture](https://img.shields.io/badge/OOP-SOLID%20%26%20Encapsulation-blueviolet)
![Pytest](https://img.shields.io/badge/Tests-10%20Passing-brightgreen?logo=pytest&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)

A clean, modular, enterprise-style **Object-Oriented Programming (OOP)** Python project modeling a **NextGen ATM Banking Engine** — featuring **Card/PIN Authentication, PIN Change Security, Cash Deposit (Credit), Cash Withdrawal (Debit), Denomination Validation, Daily Limit & Minimum Balance Protection, Balance Check, and Mini-Statement Generation**.

Built to stand out on GitHub with clear documentation, every line of code is thoroughly commented, verified by **10 automated Pytest unit tests**, packaged in a **non-root Docker container**, and automated through a **3-Stage GitHub Actions CI/CD Pipeline**.

---

## 📑 Table of Contents
1. [Project & GitHub Repository Blueprint](#-1-project--github-repository-blueprint)
2. [End-to-End CI/CD + Docker Workflow Diagram](#-2-end-to-end-cicd--docker-workflow-diagram)
3. [Complete Folder Structure & Creation Commands](#-3-complete-folder-structure--creation-commands)
4. [Complete Line-by-Line Commented Code (All 12 Files)](#-4-complete-line-by-line-commented-code-all-12-files)
5. [Run & Test Locally in VS Code (Python + Docker)](#-5-run--test-locally-in-vs-code-python--docker)
6. [Create GitHub Repo, Push Code & Inspect Live Actions Output](#-6-create-github-repo-push-code--inspect-live-actions-output)

---

## 📌 1. Project & GitHub Repository Blueprint

* **Local Project Folder Name:** `nextgen-atm-oop-cicd`
* **Recommended GitHub Repository Name:** `nextgen-atm-banking-oop-docker-cicd`
* **Default Git Branch:** `main`
* **Key Engineering Highlights:**
  * **True OOP Architecture:** Uses `Enum` transaction types, `dataclass` transaction receipts, private encapsulated fields (`__pin`, `__balance`, `__failed_attempts`), card lock protection after 3 wrong PIN attempts, and custom exception hierarchy.
  * **Automated CI Gatekeeper:** Runs `pytest` on Python 3.11 on every push/PR; blocks container build if any business rule fails.
  * **Docker Containerization:** Builds a slim `python:3.11-slim` image with a dedicated non-root user (`atmoperator`), runs unit tests inside the container, and prints a live ATM receipt in GitHub Actions logs.
  * **CD Release Packaging:** Bundles production source code, `Dockerfile`, and build metadata into a downloadable GitHub release artifact.

---

## 🏗️ 2. End-to-End CI/CD + Docker Workflow Diagram

```text
  Developer (VS Code)
         │
         ▼  git push origin main
  GitHub Repository (nextgen-atm-banking-oop-docker-cicd)
         │
         ▼  Automatically triggers .github/workflows/ci-cd-pipeline.yml
 ┌─────────────────────────────────────────────────────────────────────────┐
 │                    3-STAGE GITHUB ACTIONS PIPELINE                      │
 │                                                                         │
 │  [STAGE 1: CI - Quality & Unit Tests]                                   │
 │   ├── Checkout code & set up Python 3.11                                │
 │   └── Run 10 Pytest unit tests (PIN lock, credit, debit, limits)        │
 │                │ (100% Passed)                                          │
 │                ▼                                                        │
 │  [STAGE 2: Docker - Build & Container Verification]                     │
 │   ├── Build image: nextgen-atm-app:v<run_number>                        │
 │   ├── Execute Pytest inside isolated Docker container                   │
 │   └── Run live ATM banking simulation & print receipt in logs           │
 │                │ (Container Verified)                                   │
 │                ▼                                                        │
 │  [STAGE 3: CD - Production Artifact Packaging]                          │
 │   └── Package src/, Dockerfile, BUILD_INFO.txt ──▶ Upload Release ZIP   │
 └─────────────────────────────────────────────────────────────────────────┘
```

---

## 📂 3. Complete Folder Structure & Creation Commands

### Target Project Tree
```text
nextgen-atm-oop-cicd/
├── .github/
│   └── workflows/
│       └── ci-cd-pipeline.yml      # 3-Stage GitHub Actions CI + Docker + CD workflow
├── src/
│   ├── __init__.py                 # Marks src as a Python package
│   ├── exceptions.py               # Custom ATM domain & security exceptions
│   ├── account.py                  # BankAccount OOP class (encapsulation, PIN lock, ledger)
│   ├── atm_terminal.py             # ATMTerminal service (credit, debit, balance, statement)
│   └── main.py                     # Executable ATM session demo script
├── tests/
│   ├── __init__.py                 # Marks tests as a Python package
│   └── test_atm_engine.py          # 10 comprehensive Pytest unit tests
├── .dockerignore                   # Excludes local venv, git, and cache from Docker image
├── .gitignore                      # Excludes venv, __pycache__, and build outputs from Git
├── Dockerfile                      # Multi-step container blueprint for the ATM engine
├── requirements.txt                # Project dependency specification (pytest)
└── README.md                       # Complete repository documentation & setup guide
```

### One-Shot Terminal Commands to Create This Structure (VS Code Git Bash)

Open **VS Code**, open the terminal (`Ctrl + \``) with **Git Bash**, and execute:

#### Step A: Create and enter the project directory
```bash
mkdir nextgen-atm-oop-cicd
cd nextgen-atm-oop-cicd
```

#### Step B: Create all required subdirectories
```bash
mkdir -p .github/workflows src tests
```

#### Step C: Create all 12 empty files in their exact folders
```bash
# 1. Create GitHub Actions workflow file
touch .github/workflows/ci-cd-pipeline.yml

# 2. Create Python OOP source files inside src/
touch src/__init__.py src/exceptions.py src/account.py src/atm_terminal.py src/main.py

# 3. Create Pytest unit test files inside tests/
touch tests/__init__.py tests/test_atm_engine.py

# 4. Create Docker, Git, requirements, and README files
touch Dockerfile .dockerignore .gitignore requirements.txt README.md
```

#### Step D: Verify created structure and open in VS Code
```bash
find . -maxdepth 3 -not -path '*/.*' -o -path './.github*' -o -path './.gitignore' -o -path './.dockerignore'
code .
```

> **Windows PowerShell Alternative:**
> ```powershell
> mkdir nextgen-atm-oop-cicd; cd nextgen-atm-oop-cicd
> mkdir .github\workflows, src, tests
> New-Item .github\workflows\ci-cd-pipeline.yml, src\__init__.py, src\exceptions.py, srcccount.py, srctm_terminal.py, src\main.py, tests\__init__.py, tests	est_atm_engine.py, Dockerfile, .dockerignore, .gitignore, requirements.txt, README.md
> code .
> ```

---

## 💻 4. Complete Line-by-Line Commented Code (All 12 Files)

Copy and paste the exact code below into each file in VS Code and save (`Ctrl + S`).

---

### File 1: `src/__init__.py`
```python
# Marks the 'src' directory as a Python package so modules can be imported cleanly.
```

---

### File 2: `src/exceptions.py`
```python
class ATMSystemError(Exception):
    """Base exception class for all errors raised by the NextGen ATM system."""
    pass


class InvalidPinError(ATMSystemError):
    """Raised when a customer enters an incorrect 4-digit PIN or invalid PIN format."""
    pass


class CardBlockedError(ATMSystemError):
    """Raised when a card is locked after 3 consecutive failed PIN attempts."""
    pass


class InvalidAmountError(ATMSystemError):
    """Raised when transaction amount is zero, negative, or violates ATM note rules."""
    pass


class InsufficientFundsError(ATMSystemError):
    """Raised when withdrawal breaches available balance or minimum balance rules."""
    pass


class DailyLimitError(ATMSystemError):
    """Raised when cumulative daily cash withdrawals exceed the allowed daily cap."""
    pass
```

---

### File 3: `src/account.py`
```python
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import List
from src.exceptions import InvalidPinError, CardBlockedError, InvalidAmountError


class TransactionType(Enum):
    """Enumeration defining standardized banking ledger transaction types."""
    OPENING_CREDIT = "OPENING_CREDIT"
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"


@dataclass(frozen=True)
class TransactionRecord:
    """Immutable data object representing a single ATM receipt/ledger entry."""
    timestamp: str
    tx_type: TransactionType
    amount: float
    balance_after: float


class BankAccount:
    """
    Represents a customer bank account with strict OOP encapsulation.
    Protects sensitive attributes (__pin, __balance, __is_blocked) from direct modification.
    """

    MAX_PIN_ATTEMPTS: int = 3

    def __init__(self, account_number: str, holder_name: str, pin: str, initial_balance: float = 0.0):
        # Enforce 4-digit numeric PIN rule during account creation
        if not (pin.isdigit() and len(pin) == 4):
            raise InvalidPinError("Account setup failed: PIN must be a 4-digit number.")

        # Prevent negative initial deposit
        if initial_balance < 0:
            raise InvalidAmountError("Initial balance cannot be negative.")

        # Public metadata attributes
        self.account_number: str = account_number
        self.holder_name: str = holder_name

        # Private encapsulated attributes (data hiding)
        self.__pin: str = pin
        self.__balance: float = float(initial_balance)
        self.__daily_withdrawn: float = 0.0
        self.__failed_attempts: int = 0
        self.__is_blocked: bool = False
        self.__transactions: List[TransactionRecord] = []

        # Record opening credit if initial balance is positive
        if initial_balance > 0:
            self._append_record(TransactionType.OPENING_CREDIT, initial_balance)

    @property
    def balance(self) -> float:
        """Read-only property exposing current account balance safely."""
        return self.__balance

    @property
    def daily_withdrawn(self) -> float:
        """Read-only property exposing total amount withdrawn today."""
        return self.__daily_withdrawn

    @property
    def is_blocked(self) -> bool:
        """Read-only property indicating whether the ATM card is blocked."""
        return self.__is_blocked

    def authenticate(self, entered_pin: str) -> None:
        """
        Validates the entered PIN.
        Automatically blocks the card after 3 consecutive incorrect PIN attempts.
        """
        if self.__is_blocked:
            raise CardBlockedError("ATM Card is BLOCKED due to 3 failed PIN attempts.")

        if entered_pin != self.__pin:
            self.__failed_attempts += 1
            remaining = self.MAX_PIN_ATTEMPTS - self.__failed_attempts
            if remaining <= 0:
                self.__is_blocked = True
                raise CardBlockedError("Incorrect PIN. Card is now BLOCKED for security.")
            raise InvalidPinError(f"Incorrect PIN. {remaining} attempt(s) remaining.")

        # Reset failed attempt counter on successful authentication
        self.__failed_attempts = 0

    def apply_credit(self, amount: float) -> float:
        """Credits valid funds to private balance and records ledger entry."""
        self.__balance += amount
        self._append_record(TransactionType.CREDIT, amount)
        return self.__balance

    def apply_debit(self, amount: float) -> float:
        """Debits valid funds from private balance, updates daily usage, and logs ledger."""
        self.__balance -= amount
        self.__daily_withdrawn += amount
        self._append_record(TransactionType.DEBIT, amount)
        return self.__balance

    def _append_record(self, tx_type: TransactionType, amount: float) -> None:
        """Internal helper to create and store an immutable TransactionRecord."""
        record = TransactionRecord(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            tx_type=tx_type,
            amount=round(amount, 2),
            balance_after=round(self.__balance, 2),
        )
        self.__transactions.append(record)

    def get_statement(self) -> List[TransactionRecord]:
        """Returns a copy of all transaction records to prevent external mutation."""
        return list(self.__transactions)
```

---

### File 4: `src/atm_terminal.py`
```python
from typing import List
from src.account import BankAccount, TransactionRecord
from src.exceptions import (
    InvalidAmountError,
    InsufficientFundsError,
    DailyLimitError,
)


class ATMTerminal:
    """
    Service layer representing a physical ATM machine.
    Coordinates authentication, cash credit, cash debit, balance inquiry, and mini-statements.
    """

    # ATM operational constants
    MIN_BALANCE_LIMIT: float = 1000.0
    DAILY_WITHDRAWAL_LIMIT: float = 25000.0

    def __init__(self, terminal_id: str, branch_name: str):
        self.terminal_id: str = terminal_id
        self.branch_name: str = branch_name

    def check_balance(self, account: BankAccount, pin: str) -> float:
        """Authenticates PIN and returns the current account balance."""
        account.authenticate(pin)
        return account.balance

    def deposit(self, account: BankAccount, pin: str, amount: float) -> float:
        """Authenticates PIN and credits a positive amount into the account."""
        account.authenticate(pin)

        # Reject zero or negative deposit amounts
        if amount <= 0:
            raise InvalidAmountError("Deposit amount must be greater than zero.")

        return account.apply_credit(amount)

    def withdraw(self, account: BankAccount, pin: str, amount: float) -> float:
        """
        Authenticates PIN and dispenses cash after enforcing:
        1. Positive amount in multiples of INR 100
        2. Daily withdrawal cap (INR 25,000)
        3. Minimum balance protection (INR 1,000)
        """
        account.authenticate(pin)

        # Rule 1: ATM dispenses notes only in multiples of 100
        if amount <= 0 or amount % 100 != 0:
            raise InvalidAmountError("Withdrawal amount must be a positive multiple of 100.")

        # Rule 2: Enforce daily ATM withdrawal limit
        if (account.daily_withdrawn + amount) > self.DAILY_WITHDRAWAL_LIMIT:
            raise DailyLimitError(
                f"Daily withdrawal limit of INR {self.DAILY_WITHDRAWAL_LIMIT:.2f} exceeded."
            )

        # Rule 3: Ensure minimum account balance remains after withdrawal
        if (account.balance - amount) < self.MIN_BALANCE_LIMIT:
            raise InsufficientFundsError(
                f"Insufficient balance. Minimum balance of INR {self.MIN_BALANCE_LIMIT:.2f} required."
            )

        return account.apply_debit(amount)

    def get_mini_statement(self, account: BankAccount, pin: str) -> List[TransactionRecord]:
        """Authenticates PIN and returns chronological transaction history."""
        account.authenticate(pin)
        return account.get_statement()
```

---

### File 5: `src/main.py`
```python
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
```

---

### File 6: `tests/__init__.py`
```python
# Marks the 'tests' directory as a Python package.
```

---

### File 7: `tests/test_atm_engine.py`
```python
import pytest
from src.account import BankAccount, TransactionType
from src.atm_terminal import ATMTerminal
from src.exceptions import (
    InvalidPinError,
    CardBlockedError,
    InvalidAmountError,
    InsufficientFundsError,
    DailyLimitError,
)


@pytest.fixture
def atm_context():
    """Provides a fresh ATMTerminal and BankAccount (INR 15,000) for each unit test."""
    atm = ATMTerminal(terminal_id="ATM-QA-01", branch_name="QA Lab")
    account = BankAccount(
        account_number="TEST10001",
        holder_name="QA User",
        pin="1234",
        initial_balance=15000.0,
    )
    return atm, account


def test_balance_inquiry_success(atm_context):
    """Verify balance inquiry returns accurate balance with valid PIN."""
    atm, account = atm_context
    assert atm.check_balance(account, "1234") == 15000.0


def test_wrong_pin_raises_invalid_pin_error(atm_context):
    """Verify single incorrect PIN raises InvalidPinError."""
    atm, account = atm_context
    with pytest.raises(InvalidPinError):
        atm.check_balance(account, "9999")


def test_card_blocks_after_three_failed_pin_attempts(atm_context):
    """Verify ATM card locks automatically on the 3rd consecutive wrong PIN."""
    atm, account = atm_context
    with pytest.raises(InvalidPinError):
        atm.check_balance(account, "0001")
    with pytest.raises(InvalidPinError):
        atm.check_balance(account, "0002")
    with pytest.raises(CardBlockedError):
        atm.check_balance(account, "0003")
    assert account.is_blocked is True


def test_deposit_credit_increases_balance(atm_context):
    """Verify valid cash deposit increases account balance."""
    atm, account = atm_context
    assert atm.deposit(account, "1234", 5000.0) == 20000.0


def test_deposit_zero_or_negative_rejected(atm_context):
    """Verify zero or negative deposit raises InvalidAmountError."""
    atm, account = atm_context
    with pytest.raises(InvalidAmountError):
        atm.deposit(account, "1234", 0)
    with pytest.raises(InvalidAmountError):
        atm.deposit(account, "1234", -500.0)


def test_withdraw_debit_success(atm_context):
    """Verify valid withdrawal in multiples of 100 deducts funds properly."""
    atm, account = atm_context
    assert atm.withdraw(account, "1234", 3500.0) == 11500.0


def test_withdraw_non_multiple_of_100_rejected(atm_context):
    """Verify amounts not divisible by 100 raise InvalidAmountError."""
    atm, account = atm_context
    with pytest.raises(InvalidAmountError):
        atm.withdraw(account, "1234", 550.0)


def test_withdraw_minimum_balance_guardrail(atm_context):
    """Verify withdrawal leaving less than INR 1,000 minimum balance is blocked."""
    atm, account = atm_context
    with pytest.raises(InsufficientFundsError):
        atm.withdraw(account, "1234", 14500.0)


def test_withdraw_daily_limit_guardrail():
    """Verify cumulative withdrawals above INR 25,000 daily cap raise DailyLimitError."""
    atm = ATMTerminal(terminal_id="ATM-QA-02", branch_name="Corporate Branch")
    high_value_acc = BankAccount("TEST99999", "Corporate User", "5678", initial_balance=60000.0)
    atm.withdraw(high_value_acc, "5678", 20000.0)
    with pytest.raises(DailyLimitError):
        atm.withdraw(high_value_acc, "5678", 6000.0)


def test_mini_statement_chronological_records(atm_context):
    """Verify mini-statement captures opening credit, deposit, and withdrawal in order."""
    atm, account = atm_context
    atm.deposit(account, "1234", 2000.0)
    atm.withdraw(account, "1234", 1000.0)
    statement = atm.get_mini_statement(account, "1234")

    assert len(statement) == 3
    assert statement[0].tx_type == TransactionType.OPENING_CREDIT
    assert statement[1].tx_type == TransactionType.CREDIT
    assert statement[2].tx_type == TransactionType.DEBIT
    assert statement[2].balance_after == 16000.0
```

---

### File 8: `requirements.txt`
```text
# Unit testing framework executed during CI and Docker container verification
pytest==8.3.4
```

---

### File 9: `Dockerfile`
```dockerfile
# Use official lightweight Python 3.11 runtime image
FROM python:3.11-slim

# Configure Python environment variables for clean container execution
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

# Set application root directory inside container
WORKDIR /app

# Copy requirements first to leverage Docker layer caching
COPY requirements.txt .

# Install Python dependencies without leaving pip cache files
RUN pip install --no-cache-dir -r requirements.txt

# Copy OOP application code and Pytest suite into container
COPY src/ ./src/
COPY tests/ ./tests/

# Create a non-root user for container security hardening
RUN useradd --create-home atmoperator
USER atmoperator

# Default command executed when container starts
CMD ["python", "src/main.py"]
```

---

### File 10: `.dockerignore`
```text
# Exclude Git files, virtual environments, and local caches from Docker build context
.git/
.github/
__pycache__/
*.py[cod]
.pytest_cache/
venv/
.venv/
release_build/
README.md
```

---

### File 11: `.gitignore`
```text
# Byte-compiled Python files
__pycache__/
*.py[cod]
*$py.class

# Virtual environments
venv/
.venv/
env/

# Test & build outputs
.pytest_cache/
release_build/
dist/
build/

# IDE & OS metadata
.vscode/
.DS_Store
```

---

### File 12: `.github/workflows/ci-cd-pipeline.yml`
```yaml
name: NextGen ATM CI/CD & Docker Pipeline

# Trigger workflow automatically on push or pull request to main branch
on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  # =====================================================================
  # STAGE 1: Continuous Integration (CI) - Automated Pytest Verification
  # =====================================================================
  ci-unit-tests:
    name: Stage 1 - CI Pytest Suite
    runs-on: ubuntu-latest

    steps:
      # Step 1: Checkout repository code
      - name: Checkout Code
        uses: actions/checkout@v4

      # Step 2: Set up Python 3.11 environment
      - name: Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      # Step 3: Install required dependencies
      - name: Install Dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      # Step 4: Execute all 10 unit tests
      - name: Run 10 OOP Unit Tests
        env:
          PYTHONPATH: .
        run: pytest -v

  # =====================================================================
  # STAGE 2: Containerization (Docker) - Build & Smoke Test Container
  # =====================================================================
  docker-build-and-run:
    name: Stage 2 - Docker Build & Container Verification
    runs-on: ubuntu-latest
    # Execute Docker stage only if all Stage 1 unit tests pass
    needs: ci-unit-tests

    steps:
      # Step 1: Checkout repository code
      - name: Checkout Code
        uses: actions/checkout@v4

      # Step 2: Build Docker image tagged with GitHub run number
      - name: Build NextGen ATM Docker Image
        run: docker build -t nextgen-atm-app:v${{ github.run_number }} .

      # Step 3: Run Pytest suite inside the Docker container
      - name: Verify Unit Tests Inside Docker
        run: docker run --rm nextgen-atm-app:v${{ github.run_number }} pytest -v

      # Step 4: Execute live ATM session inside Docker and print output in logs
      - name: Run Live ATM Demo Inside Docker
        run: docker run --rm nextgen-atm-app:v${{ github.run_number }}

  # =====================================================================
  # STAGE 3: Continuous Deployment (CD) - Package Release Artifact
  # =====================================================================
  cd-package-artifact:
    name: Stage 3 - CD Release Packaging
    runs-on: ubuntu-latest
    # Execute CD only after Docker build & container verification succeed on main
    needs: docker-build-and-run
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'

    steps:
      # Step 1: Checkout repository code
      - name: Checkout Code
        uses: actions/checkout@v4

      # Step 2: Bundle verified code, Dockerfile, and build info
      - name: Assemble Release Package
        run: |
          mkdir -p release_build
          cp -r src Dockerfile requirements.txt README.md release_build/
          echo "Project      : NextGen ATM Banking Engine (OOP + Docker)" > release_build/BUILD_INFO.txt
          echo "Build Number : ${{ github.run_number }}" >> release_build/BUILD_INFO.txt
          echo "Commit SHA   : ${{ github.sha }}" >> release_build/BUILD_INFO.txt
          echo "Docker Image : nextgen-atm-app:v${{ github.run_number }}" >> release_build/BUILD_INFO.txt

      # Step 3: Upload downloadable release ZIP to GitHub Actions
      - name: Upload Release Artifact
        uses: actions/upload-artifact@v4
        with:
          name: nextgen-atm-release-v${{ github.run_number }}
          path: release_build/
```

---

## 🧪 5. Run & Test Locally in VS Code (Python + Docker)

### Part A: Local Python & Pytest Execution (VS Code Git Bash)
```bash
# 1. Create and activate virtual environment
python -m venv venv
source venv/Scripts/activate

# 2. Install pytest
pip install -r requirements.txt

# 3. Run all 10 unit tests locally
PYTHONPATH=. pytest -v

# 4. Run live ATM session simulation
PYTHONPATH=. python src/main.py
```

### Part B: Local Docker Build & Execution (If Docker Desktop is installed)
```bash
# 1. Build the Docker image
docker build -t nextgen-atm-app:local .

# 2. Run the live ATM session inside Docker
docker run --rm nextgen-atm-app:local

# 3. Run unit tests inside Docker
docker run --rm nextgen-atm-app:local pytest -v
```

---

## 🚀 6. Create GitHub Repo, Push Code & Inspect Live Actions Output

### Step 1: Create a Clean Repository on GitHub
1. Sign in to [GitHub](https://github.com) and click **`+` -> New repository**.
2. Set **Repository name** to: **`nextgen-atm-banking-oop-docker-cicd`**
3. Add a clear description: *"NextGen ATM Banking Engine in Python OOP with Pytest, Docker, and 3-Stage GitHub Actions CI/CD"*.
4. Choose **Public** and leave **Add a README file**, **.gitignore**, and **license** unchecked.
5. Click **Create repository**.

### Step 2: Initialize Git & Push from VS Code Terminal
```bash
git init
git add .
git commit -m "feat: add NextGen ATM OOP banking engine with Docker and CI/CD"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/nextgen-atm-banking-oop-docker-cicd.git
git push -u origin main
```

### Step 3: Verify Pipeline Output on GitHub Actions
1. Open your repository on GitHub and click the **Actions** tab.
2. Select the workflow run **`feat: add NextGen ATM OOP banking engine with Docker and CI/CD`**.
3. Inspect all 3 automated stages:
   * **Stage 1 - CI Pytest Suite:** Expand **Run 10 OOP Unit Tests** to confirm all `10 passed`.
   * **Stage 2 - Docker Build & Container Verification:** Expand **Run Live ATM Demo Inside Docker** to view the ATM receipt, balance updates, and guardrail logs printed directly from inside the Docker container.
   * **Stage 3 - CD Release Packaging:** Click **Summary** (top-left) -> scroll to **Artifacts** -> download **`nextgen-atm-release-v1`**.

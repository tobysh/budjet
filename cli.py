from data import get_accounts
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

MARKDOWN = """
# BudJet CLI
"""

table = Table(title="Accounts")

table.add_column("Account Name", justify="right", style="cyan", no_wrap=True)
table.add_column("Balance", style="magenta")
table.add_column("Interest Rate", justify="right", style="green")
table.add_column("Rate Type", justify="right", style="green")
table.add_column("Interest Frequency", justify="right", style="green")
table.add_column("Interest Day", justify="right", style="green")

accounts = get_accounts()
md = Markdown(MARKDOWN)
console = Console()
console.print(md)
print(accounts[0])
for account in accounts:
    table.add_row(account[1], account[2], account[3], account[4])

console.print(table)


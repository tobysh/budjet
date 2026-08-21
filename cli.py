from data import get_accounts
from rich.console import Console
from rich.markdown import Markdown
from rich.table import Table

MARKDOWN = """
# BudJet CLI
"""

table = Table(title="Accounts")

table.add_column("ID", justify="right", style="cyan", no_wrap=True)
table.add_column("Account Name", justify="right", style="cyan", no_wrap=True)
table.add_column("Balance", style="magenta")
table.add_column("Interest Rate", justify="center", style="green")
table.add_column("Rate Type", justify="right", style="green")
table.add_column("Interest Frequency", justify="right", style="green")
table.add_column("Interest Day", justify="right", style="green")

accounts = get_accounts()
md = Markdown(MARKDOWN)
console = Console()
console.print(md)
for account in accounts:
    table.add_row(str(account[0]), account[1], str(account[2]), str(account[3])+"%", account[4], account[5], account[6])

console.print(table)
selected_id = console.input("Enter the account ID that you'd like to select:\n[green]>")


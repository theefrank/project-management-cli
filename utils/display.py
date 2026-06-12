from rich.console import Console
from rich.table import Table

console = Console()


def display_users(users):

    table = Table(title="Users")

    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")

    for user in users:
        table.add_row(
            str(user["id"]),
            user["name"],
            user["email"]
        )

    console.print(table)
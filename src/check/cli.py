from typing import Optional
import typer
from datetime import date
from check.storage import load_expenses, save_expenses

app = typer.Typer()

expenses = load_expenses()
today = date.today()

@app.command()
def add(descr: str, amount: int):
    expenses.append({
        "ID": len(expenses) + 1,
        "Date": today.isoformat(),
        "Description": descr,
        "Amount": amount
    })

    save_expenses(expenses)
    typer.echo(f"Expense added successfully (ID: {len(expenses)})")


@app.command()
def s_list():
    typer.echo(f"ID   DATE        Description   Amount")
    for a in expenses:
        typer.echo(f"{a['ID']}    {a['Date']}  {a['Description']}        ${a['Amount']}")


@app.command()
def summary(month: Optional[int] = typer.Argument(None)):
    s_amount = 0
    if month is not None:
        for a in expenses:
            if month == int(a["Date"].split("-")[1]):
                print(f"mes selecionado{month} e mes da conta {a["Date"].split("-")[1]}")
                s_amount += a["Amount"]
        typer.echo(f"Toral expenses: ${s_amount}")
        return
    for a in expenses:
        s_amount += a["Amount"]
    typer.echo(f"Toral expenses: ${s_amount}")


@app.command()
def delete(id: int):
    if id < 1 or id > len(expenses):
        typer.echo("❌ ID inválido")
        return
    
    removed = expenses.pop(id -1)
    save_expenses(expenses)

    typer.echo(f"🗑️ Expense removed: {removed['Description']}")
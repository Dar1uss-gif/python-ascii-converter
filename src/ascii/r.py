from rich import inspect, print
from rich.color import Color
from rich.console import Console

console = Console(width=100)

style = "bold white on blue"
console.print("Rich", style=style)
console.print("Rich", style=style, justify="left")
console.print("Rich", style=style, justify="center")
console.print("Rich", style=style, justify="right")
print("[rgb(0,0,0)]Це текст із кастомним RGB кольором![/rgb(0,0,0)] 🧡")
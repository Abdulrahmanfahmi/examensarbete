from pathlib import Path

# Var databasen ligger
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "db" / "flyttningar.duckdb"

# Färger: blå = växer / inflyttning, orange = krymper / utflyttning
BLA = "#4c9be8"
ORANGE = "#e8744c"

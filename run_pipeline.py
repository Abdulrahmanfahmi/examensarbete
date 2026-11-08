import subprocess
import sys

from src import extract, load, transform


def steg(namn, funktion):
    print(f"\n=== {namn} ===")
    funktion()


def main():
    if "--offline" in sys.argv:
        print("Hoppar över hämtningen från SCB (--offline)")
    else:
        steg("1. Hämtar data från SCB", extract.main)
    steg("2. Läser in i DuckDB", load.main)
    steg("3. Gör datan ren", transform.main)

    print("\n=== 4. Kör testerna ===")
    resultat = subprocess.run([sys.executable, "-m", "pytest", "-q"])
    if resultat.returncode != 0:
        print("\nTesterna misslyckades. Pipelinen stoppas.")
        sys.exit(1)
    print("\nKlart! Alla tester passerade.")


if __name__ == "__main__":
    main()
import argparse
parser = argparse.ArgumentParser(description="Simple program to check disc status")

parser.add_argument("-test", action="store_true",help="starts tests")
parser.add_argument("--path", type=str, help="put here path")
parser.add_argument("--warning", type=int, help="set treash hold")
parser.add_argument("--critical", type=int, help="set critical treashhold")
parser.add_argument("--output", type=str, help="set aditional output")

args = parser.parse_args()

if args.path:
    print(f"-> Otrzymano ścieżkę: {args.path}")
else:
    print("-> Nie podano żadnej ścieżki.")

if args.test:
    print("-> Tryb testowy włączony.")


import argparse
from bot.orders import place_order

parser = argparse.ArgumentParser()
parser.add_argument("--symbol", required=True)
parser.add_argument("--side", choices=['BUY', 'SELL'], required=True)
parser.add_argument("--type", choices=['MARKET', 'LIMIT'], required=True)
parser.add_argument("--qty", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()
response = place_order(args.symbol, args.side, args.type, args.qty, args.price)
print(f"Result: {response}")
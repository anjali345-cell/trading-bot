from bot.client import get_binance_client
from bot.logging_config import logger

def place_order(symbol, side, order_type, quantity, price=None):
    client = get_binance_client()
    try:
        # Dictionary for order parameters
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity
        }
        
        # If limit order, add price and time in force
        if order_type.upper() == 'LIMIT':
            params['price'] = price
            params['timeInForce'] = 'GTC' # Good Till Cancelled

        logger.info(f"Sending Order: {params}")
        response = client.futures_create_order(**params)
        
        logger.info(f"Order Successful: {response['orderId']}")
        return response

    except Exception as e:
        logger.error(f"Order Failed: {str(e)}")
        return {"error": str(e)}
from abc import ABC, abstractmethod


class CryptoAsset(ABC):
    def __init__(self, symbol, current_price):
        self.symbol = symbol
        self.current_price = current_price

    @abstractmethod
    def calculate_trading_fee(self, amount_in_inr):
        pass


class BitcoinAsset(CryptoAsset):
    def __init__(self, symbol="BTC", current_price=4000000):
        super().__init__(symbol, current_price)

    def calculate_trading_fee(self, amount_in_inr):
        fee = (1.5 / 100) * amount_in_inr + 500   
        return fee  
class AltcoinAsset(CryptoAsset):
    def __init__(self, symbol, current_price):
        super().__init__(symbol, current_price)

    def calculate_trading_fee(self, amount_in_inr):
        fee = (0.8 / 100) * amount_in_inr + 100  
        return fee  


class TraderAccount:
    def __init__(self, portfolio_balance):
        self.__portfolio_balance = portfolio_balance
        self.__crypto_holdings = {} 

    def get_balance(self):
        return self.__portfolio_balance

    def execute_trade(self, crypto_asset_object, amount_to_invest):
        
        fee = crypto_asset_object.calculate_trading_fee(amount_to_invest)
        total_cost = amount_to_invest + fee

        if total_cost <= self.__portfolio_balance:
            self.__portfolio_balance -= total_cost
            quantity = amount_to_invest / crypto_asset_object.current_price
            symbol = crypto_asset_object.symbol

            
            if symbol in self.__crypto_holdings:
                self.__crypto_holdings[symbol] += quantity
            else:
                self.__crypto_holdings[symbol] = quantity

            print(f"✅ Bought {quantity:.6f} {symbol}! Trade Fee: ₹{fee:.2f} | Total Paid: ₹{total_cost:.2f} | Remaining Balance: ₹{self.__portfolio_balance:.2f}")
        else:
            print(f"❌ Insufficient Funds! Total Cost: ₹{total_cost:.2f} | Balance: ₹{self.__portfolio_balance:.2f}")

# TEST  CODE
if __name__ == "__main__":
    trader = TraderAccount(100000)  
    btc = BitcoinAsset()
    eth = AltcoinAsset("ETH", 250000)

    print("--- 🚀 EXECUTING TRADES ---")
    trader.execute_trade(btc, 50000)  
    trader.execute_trade(eth, 30000)  
    trader.execute_trade(btc, 30000) 

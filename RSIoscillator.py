from backtesting import Backtest, Strategy
from backtesting.test import SMA, GOOG
from backtesting.lib import crossover
import matplotlib.pyplot
import talib
class RSIOscillator(Strategy):
    upper_bound = 70
    lower_bound = 30
    def init(self):
        self.rsi = self.I(talib.RSI, self.data.Close, 14)
    def next(self):
        if crossover(self.rsi, self.upper_bound):
            self.position.close()
        else:
            self.buy()

instance1 = Backtest(GOOG, RSIOscillator, cash = 100_000_000)
results = instance1.run()
print(results)
results.plot()

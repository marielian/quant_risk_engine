"""
TradeCleaner: A class for cleaning and preprocessing trade data using Polars.
"""
import polars as pl

class TradeCleaner:
    def __init__(self, file_path: str):
        self.filepath = file_path
        self.df = None

    def load_data(self):
        self.df = pl.scan_csv(self.filepath)

    def clean_data(self):
        self.df = (
            self.df
            .unique(subset=["TradeID"])
            .filter(pl.col("Price")
            .is_not_null())
            .with_columns(
                (pl.col("Price") * pl.col("Quantity"))
                .alias("Notional_Value")
            )
        )
    
    def save_parquet(self, output_path: str):
        self.df.collect().write_parquet(output_path)


if __name__ == "__main__":
    cleaner = TradeCleaner("trades.csv")

    cleaner.load_data()
    cleaner.clean_data()
    cleaner.save_parquet("clean_trades.parquet")
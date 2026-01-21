#!/usr/bin/env python3
"""
Simple CLI calculator for crypto traders to size positions.

Given a symbol, account balance, risk percent, entry price, stop-loss price,
and leverage, the tool computes:
1) Risk amount (account currency)
2) Position size in coin units
3) Notional value at entry
4) Margin required (isolated) at the selected leverage
"""

from dataclasses import dataclass


@dataclass
class PositionInput:
    symbol: str
    account_balance: float
    risk_percent: float  # expressed as percent, e.g. 1.5 = 1.5%
    entry_price: float
    stop_price: float
    leverage: float

    def validate(self) -> None:
        if self.account_balance <= 0:
            raise ValueError("Account balance must be positive.")
        if not (0 < self.risk_percent < 100):
            raise ValueError("Risk percent should be between 0 and 100.")
        if self.entry_price <= 0 or self.stop_price <= 0:
            raise ValueError("Prices must be positive.")
        if self.leverage <= 0:
            raise ValueError("Leverage must be positive.")
        if self.entry_price == self.stop_price:
            raise ValueError("Entry and stop prices cannot be equal.")


@dataclass
class PositionResult:
    risk_amount: float
    position_size: float  # in coin units
    notional_value: float
    required_margin: float


def calculate_position(inputs: PositionInput) -> PositionResult:
    inputs.validate()
    risk_amount = inputs.account_balance * (inputs.risk_percent / 100.0)
    price_diff = abs(inputs.entry_price - inputs.stop_price)
    position_size = risk_amount / price_diff
    notional_value = position_size * inputs.entry_price
    required_margin = notional_value / inputs.leverage
    return PositionResult(
        risk_amount=risk_amount,
        position_size=position_size,
        notional_value=notional_value,
        required_margin=required_margin,
    )


def prompt_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    print("=== Crypto Position Size Calculator ===")
    symbol = input("Symbol (e.g. BTCUSDT): ").strip().upper()
    account_balance = prompt_float("Account balance (quote currency, e.g. USDT): ")
    risk_percent = prompt_float("Risk percent per trade (e.g. 1.5 for 1.5%): ")
    entry_price = prompt_float("Entry price: ")
    stop_price = prompt_float("Stop-loss price: ")
    leverage = prompt_float("Leverage (e.g. 10 for 10x): ")

    try:
        inputs = PositionInput(
            symbol=symbol,
            account_balance=account_balance,
            risk_percent=risk_percent,
            entry_price=entry_price,
            stop_price=stop_price,
            leverage=leverage,
        )
        result = calculate_position(inputs)
    except ValueError as err:
        print(f"Error: {err}")
        return

    direction = "long" if entry_price < stop_price else "short"
    print("\n--- Result ---")
    print(f"Symbol: {symbol} ({direction})")
    print(f"Risk amount: {result.risk_amount:,.4f}")
    print(f"Position size: {result.position_size:,.6f} {symbol.rstrip('USDT').rstrip('USD')}")
    print(f"Notional at entry: {result.notional_value:,.4f}")
    print(f"Required margin @ {leverage}x: {result.required_margin:,.4f}")
    print("\nNote: Margin shown for isolated mode. Add buffers for fees/slippage.")


if __name__ == "__main__":
    main()

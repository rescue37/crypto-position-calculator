#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import asdict
from typing import Any

from flask import Flask, jsonify, render_template, request

from crypto_position_calculator import PositionInput, calculate_position

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


def _to_float(val: Any, field: str) -> float:
    try:
        return float(val)
    except (TypeError, ValueError):
        raise ValueError(f"Invalid number for '{field}'.")


@app.post("/calculate")
def calculate():
    payload = request.get_json(silent=True) or {}

    try:
        inputs = PositionInput(
            symbol=str(payload.get("symbol", "")).strip().upper(),
            account_balance=_to_float(payload.get("account_balance"), "account_balance"),
            risk_percent=_to_float(payload.get("risk_percent"), "risk_percent"),
            entry_price=_to_float(payload.get("entry_price"), "entry_price"),
            stop_price=_to_float(payload.get("stop_price"), "stop_price"),
            leverage=_to_float(payload.get("leverage"), "leverage"),
        )
        result = calculate_position(inputs)
        direction = "long" if inputs.entry_price < inputs.stop_price else "short"
        return jsonify(
            ok=True,
            inputs=asdict(inputs),
            direction=direction,
            result=asdict(result),
        )
    except ValueError as err:
        return jsonify(ok=False, error=str(err)), 400


if __name__ == "__main__":
    # Local server (can be exposed to LAN by setting HOST=0.0.0.0)
    import os

    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("DEBUG", "0") == "1"
    app.run(host=host, port=port, debug=debug)


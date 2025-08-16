#!/usr/bin/env bash
# Backtest
python backtest.py --config config.yaml
# Run paper mode
python bot.py --config config.yaml --mode PAPER

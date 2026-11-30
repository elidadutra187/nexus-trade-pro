# -*- coding: utf-8 -*-
"""
NEXUS TRADE PRO - Modulo de Integracao com Corretoras
Somente simulacao local. Integracao de corretora real desabilitada.

Para usar MetaTrader 5:
1. Instale: pip install MetaTrader5
2. Baixe o MetaTrader 5 da sua corretora
3. Configure as credenciais no .env
"""

import os
import math
from datetime import datetime
from dotenv import load_dotenv
from abc import ABC, abstractmethod

# Carregar .env da raiz do projeto
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# Configuracoes do .env
TRADING_MODE = os.getenv("TRADING_MODE", "PAPER").strip().upper()
if TRADING_MODE != "PAPER":
    raise ValueError("Only PAPER simulation is supported; live execution is disabled")
BROKER_NAME = os.getenv("BROKER_NAME", "MT5")
MAX_ORDER_VALUE = float(os.getenv("MAX_ORDER_VALUE", 1000))
DAILY_LOSS_LIMIT = float(os.getenv("DAILY_LOSS_LIMIT", 500))
RISK_PER_TRADE = float(os.getenv("RISK_PER_TRADE", 2.0))
STOP_LOSS_PERCENT = float(os.getenv("STOP_LOSS_PERCENT", 3.0))
TAKE_PROFIT_PERCENT = float(os.getenv("TAKE_PROFIT_PERCENT", 6.0))


class BrokerInterface(ABC):
    """Interface base para corretoras"""

    @abstractmethod
    def connect(self) -> bool:
        pass

    @abstractmethod
    def disconnect(self) -> bool:
        pass

    @abstractmethod
    def get_balance(self) -> dict:
        pass

    @abstractmethod
    def get_positions(self) -> list:
        pass

    @abstractmethod
    def buy(self, symbol: str, quantity: int, price: float = 0, stop_loss: float = 0, take_profit: float = 0) -> dict:
        pass

    @abstractmethod
    def sell(self, symbol: str, quantity: int, price: float = 0, stop_loss: float = 0, take_profit: float = 0) -> dict:
        pass

    @abstractmethod
    def close_position(self, position_id: int) -> dict:
        pass


class PaperBroker(BrokerInterface):
    """Local long-only simulation; no execution venue or financing model."""

    def __init__(self):
        self.connected = False
        self.balance = 10000.0
        self.positions = []
        self.orders = []
        self.daily_pnl = 0.0
        self.next_id = 1

    def connect(self):
        self.connected = True
        return True

    def disconnect(self):
        self.connected = False
        return True

    @staticmethod
    def _valid(symbol, quantity, price):
        return (isinstance(symbol, str) and bool(symbol.strip())
                and type(quantity) is int and quantity > 0
                and type(price) in (int, float) and math.isfinite(price) and price > 0)

    def get_balance(self):
        market_value = sum(p['current_price'] * p['quantity'] for p in self.positions)
        return {'balance': self.balance, 'equity': self.balance + market_value,
                'margin_free': self.balance, 'daily_pnl': self.daily_pnl, 'mode': 'PAPER'}

    def get_positions(self):
        return [dict(p) for p in self.positions]

    def buy(self, symbol, quantity, price=0, stop_loss=0, take_profit=0):
        if not self.connected:
            return {'error': 'Nao conectado'}
        if not self._valid(symbol, quantity, price):
            return {'error': 'Invalid simulated order'}
        value = price * quantity
        if not math.isfinite(value) or value > MAX_ORDER_VALUE or value > self.balance:
            return {'error': 'Order exceeds available cash or configured limit'}
        for stop in (stop_loss, take_profit):
            if type(stop) not in (int, float) or not math.isfinite(stop) or stop < 0:
                return {'error': 'Invalid stop value'}
        order = {'id': self.next_id, 'symbol': symbol, 'type': 'BUY',
                 'quantity': quantity, 'price': price, 'value': value,
                 'stop_loss': stop_loss or price * (1 - STOP_LOSS_PERCENT / 100),
                 'take_profit': take_profit or price * (1 + TAKE_PROFIT_PERCENT / 100),
                 'status': 'SIMULATED', 'mode': 'PAPER',
                 'timestamp': datetime.now().isoformat()}
        self.next_id += 1
        self.orders.append(dict(order))
        self.balance -= value
        self.positions.append({'id': order['id'], 'symbol': symbol, 'type': 'BUY',
            'quantity': quantity, 'entry_price': price, 'current_price': price,
            'stop_loss': order['stop_loss'], 'take_profit': order['take_profit'],
            'pnl': 0, 'pnl_percent': 0})
        return {'success': True, 'order': dict(order)}

    def _settle(self, position, quantity, price):
        pnl = (price - position['entry_price']) * quantity
        self.balance += price * quantity
        self.daily_pnl += pnl
        position['quantity'] -= quantity
        if position['quantity'] == 0:
            self.positions.remove(position)
        order = {'id': self.next_id, 'symbol': position['symbol'], 'type': 'SELL',
                 'quantity': quantity, 'price': price, 'pnl': pnl,
                 'status': 'SIMULATED', 'mode': 'PAPER'}
        self.next_id += 1
        self.orders.append(dict(order))
        return {'success': True, 'order': order}

    def sell(self, symbol, quantity, price=0, stop_loss=0, take_profit=0):
        if not self.connected:
            return {'error': 'Nao conectado'}
        if not self._valid(symbol, quantity, price):
            return {'error': 'Invalid simulated order'}
        position = next((p for p in self.positions if p['symbol'] == symbol), None)
        if position is None or quantity > position['quantity']:
            return {'error': 'Insufficient quantity in first open lot; shorts unsupported'}
        return self._settle(position, quantity, price)

    def close_position(self, position_id):
        if not self.connected:
            return {'error': 'Nao conectado'}
        position = next((p for p in self.positions if p['id'] == position_id), None)
        if position is None:
            return {'error': 'Posicao nao encontrada'}
        if not self._valid(position['symbol'], position['quantity'], position['current_price']):
            return {'error': 'Invalid current simulation price'}
        return self._settle(position, position['quantity'], position['current_price'])


class MetaTrader5Broker(BrokerInterface):
    """Disabled compatibility stub. No MT5 import, login or order submission."""

    def connect(self):
        return False

    def disconnect(self):
        return True

    def get_balance(self):
        return {'error': 'Live broker integration is disabled'}

    def get_positions(self):
        return []

    def buy(self, *args, **kwargs):
        return {'error': 'Live broker integration is disabled'}

    def sell(self, *args, **kwargs):
        return {'error': 'Live broker integration is disabled'}

    def close_position(self, *args, **kwargs):
        return {'error': 'Live broker integration is disabled'}


def get_broker() -> BrokerInterface:
    return PaperBroker()


# Instancia global
broker = get_broker()


# === Funcoes de conveniencia ===

def connect():
    """Conectar a corretora"""
    return broker.connect()

def disconnect():
    """Desconectar da corretora"""
    return broker.disconnect()

def get_balance():
    """Obter saldo"""
    return broker.get_balance()

def get_positions():
    """Obter posicoes abertas"""
    return broker.get_positions()

def buy(symbol: str, quantity: int, price: float = 0, stop_loss: float = 0, take_profit: float = 0):
    """Executar ordem de compra"""
    return broker.buy(symbol, quantity, price, stop_loss, take_profit)

def sell(symbol: str, quantity: int, price: float = 0, stop_loss: float = 0, take_profit: float = 0):
    """Executar ordem de venda"""
    return broker.sell(symbol, quantity, price, stop_loss, take_profit)

def close_position(position_id: int):
    """Fechar posicao"""
    return broker.close_position(position_id)


if __name__ == "__main__":
    print("=" * 50)
    print("NEXUS TRADE PRO - Teste de Integracao")
    print("=" * 50)
    print(f"Modo: {TRADING_MODE}")
    print(f"Corretora: {BROKER_NAME}")
    print(f"Limite por ordem: R$ {MAX_ORDER_VALUE}")
    print(f"Stop Loss: {STOP_LOSS_PERCENT}%")
    print(f"Take Profit: {TAKE_PROFIT_PERCENT}%")
    print("=" * 50)

    if connect():
        print("[OK] Conectado!")
        balance = get_balance()
        print(f"Saldo: {balance}")

        # Teste de compra simulada
        if TRADING_MODE == "PAPER":
            result = buy("PETR4", 100, 47.50)
            print(f"Ordem teste: {result}")
            print(f"Posicoes: {get_positions()}")

        disconnect()
        print("[OK] Desconectado")
    else:
        print("[ERRO] Falha na conexao")

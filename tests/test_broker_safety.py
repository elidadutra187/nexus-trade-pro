import importlib.util
import os
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import Mock, patch

SOURCE=Path(__file__).resolve().parents[1]/'core'/'broker_integration.py'

def load(mode='PAPER'):
    spec=importlib.util.spec_from_file_location('isolated_broker',SOURCE)
    module=importlib.util.module_from_spec(spec)
    with patch.dict(os.environ,{'TRADING_MODE':mode},clear=True), patch.dict(sys.modules,{'dotenv':types.SimpleNamespace(load_dotenv=lambda *a,**k:None)}):
        spec.loader.exec_module(module)
    return module

class BrokerSafetyTests(unittest.TestCase):
    def test_default_factory_is_paper(self):
        module=load()
        self.assertIsInstance(module.broker,module.PaperBroker)

    def test_real_or_unknown_mode_cannot_arm_adapter(self):
        for mode in ('REAL','DEMO','typo'):
            with self.subTest(mode=mode),self.assertRaises(ValueError):load(mode)

    def test_direct_mt5_adapter_never_submits_even_when_connected(self):
        module=load();broker=module.MetaTrader5Broker();broker.connected=True
        broker.mt5=Mock()
        for result in (broker.buy('TEST',1,10),broker.sell('TEST',1,10),broker.close_position(123)):
            self.assertIn('error',result)
        broker.mt5.order_send.assert_not_called()
        broker.mt5.positions_get.assert_not_called()
        self.assertFalse(broker.connect())

    def test_paper_cash_settlement_does_not_count_profit_twice(self):
        broker=load().PaperBroker();broker.connect()
        self.assertTrue(broker.buy('TEST',5,100)['success'])
        self.assertTrue(broker.sell('TEST',2,110)['success'])
        self.assertEqual(broker.balance,9720)
        self.assertEqual(broker.positions[0]['quantity'],3)
        self.assertEqual(broker.daily_pnl,20)
        broker.positions[0]['current_price']=90
        self.assertTrue(broker.close_position(broker.positions[0]['id'])['success'])
        self.assertEqual(broker.balance,9990)
        self.assertEqual(broker.daily_pnl,-10)
        self.assertEqual(broker.positions,[])

    def test_invalid_orders_and_unowned_sales_do_not_change_cash(self):
        broker=load().PaperBroker();broker.connect()
        for quantity,price in ((0,10),(-1,10),(1,0),(1,float('nan')),(1,float('inf')),(1.5,10),(True,10)):
            self.assertIn('error',broker.buy('TEST',quantity,price))
        self.assertIn('error',broker.sell('TEST',1,10))
        self.assertEqual(broker.balance,10000)
        self.assertEqual(broker.positions,[])

if __name__=='__main__':unittest.main()

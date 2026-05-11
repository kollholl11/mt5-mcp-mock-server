import os
import json
import sys
import logging
from typing import Dict, List, Any, Optional

# Cấu hình logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("mt5-mcp-server")

class MT5MCPServer:
    """
    Mock MCP Server for MetaTrader 5.
    Lớp này thực thi các tools thông qua MCP protocol.
    """
    
    def __init__(self, mode: str = "mock"):
        self.mode = mode
        logger.info(f"Khởi động MT5 MCP Server ở chế độ: {self.mode}")
        
    def get_account_info(self) -> Dict[str, Any]:
        """Lấy thông tin tài khoản (Mock)"""
        if self.mode == "mock":
            return {
                "login": 12345678,
                "balance": 10000.0,
                "equity": 10500.0,
                "margin": 500.0,
                "free_margin": 10000.0,
                "margin_level": 2100.0,
                "currency": "USD",
                "leverage": 100,
                "name": "Mock Account"
            }
        return {"error": "Real MT5 mode not implemented yet"}

    def get_price(self, symbol: str) -> Dict[str, Any]:
        """Lấy giá hiện tại (Mock)"""
        if self.mode == "mock":
            import random
            base_prices = {
                "XAUUSD": 2350.50,
                "EURUSD": 1.0850,
                "GBPUSD": 1.2750,
                "BTCUSD": 65000.0
            }
            price = base_prices.get(symbol, 100.0)
            spread = 0.5 if symbol == "XAUUSD" else 0.0001
            bid = price + random.uniform(-spread, spread)
            ask = bid + spread
            return {
                "symbol": symbol,
                "bid": round(bid, 5),
                "ask": round(ask, 5),
                "time": "2024-05-11 10:00:00"
            }
        return {"error": "Real MT5 mode not implemented yet"}

    def place_order(self, symbol: str, order_type: str, volume: float, sl: Optional[float] = None, tp: Optional[float] = None) -> Dict[str, Any]:
        """Đặt lệnh (Mock)"""
        if self.mode == "mock":
            import random
            ticket = random.randint(10000000, 99999999)
            return {
                "status": "success",
                "ticket": ticket,
                "symbol": symbol,
                "order_type": order_type,
                "volume": volume,
                "price": self.get_price(symbol)["ask"] if order_type == "BUY" else self.get_price(symbol)["bid"],
                "sl": sl,
                "tp": tp,
                "comment": "Mock trade"
            }
        return {"error": "Real MT5 mode not implemented yet"}

    def get_positions(self) -> List[Dict[str, Any]]:
        """Lấy danh sách positions (Mock)"""
        if self.mode == "mock":
            return [
                {
                    "ticket": 87654321,
                    "symbol": "XAUUSD",
                    "type": "BUY",
                    "volume": 0.1,
                    "price_open": 2340.0,
                    "price_current": 2350.5,
                    "profit": 105.0,
                    "time": "2024-05-10 14:00:00"
                }
            ]
        return []

    def handle_request(self, request_json: str):
        """Xử lý request từ MCP client (stdio)"""
        try:
            request = json.loads(request_json)
            method = request.get("method")
            params = request.get("params", {})
            req_id = request.get("id")
            
            result = None
            if method == "mt5_get_account_info":
                result = self.get_account_info()
            elif method == "mt5_get_price":
                result = self.get_price(params.get("symbol", "XAUUSD"))
            elif method == "mt5_place_order":
                result = self.place_order(
                    params.get("symbol"),
                    params.get("order_type"),
                    params.get("volume"),
                    params.get("sl"),
                    params.get("tp")
                )
            elif method == "mt5_get_positions":
                result = self.get_positions()
            else:
                result = {"error": f"Unknown method: {method}"}
                
            response = {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": result
            }
            print(json.dumps(response), flush=True)
            
        except Exception as e:
            logger.error(f"Lỗi xử lý request: {e}")
            print(json.dumps({"error": str(e)}), flush=True)

if __name__ == "__main__":
    # Đọc mode từ environment variable
    mode = os.environ.get("MT5_MODE", "mock")
    server = MT5MCPServer(mode=mode)
    
    logger.info("Server sẵn sàng. Đang chờ lệnh từ stdio...")
    
    # Lặp vô hạn để đọc input từ stdin (theo chuẩn MCP stdio transport)
    while True:
        line = sys.stdin.readline()
        if not line:
            break
        server.handle_request(line)

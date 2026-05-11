# MT5 MCP Server

MCP (Model Context Protocol) server cho MetaTrader 5 - cho phép AI agents tương tác với MT5 terminal thông qua giao thức chuẩn.

## Tính năng

### Phiên bản Mock (Hiện tại)
- ✅ Lấy thông tin tài khoản (balance, equity, margin)
- ✅ Lấy danh sách positions đang mở
- ✅ Lấy lịch sử orders
- ✅ Lấy giá real-time của symbols
- ✅ Đặt lệnh market order (BUY/SELL)
- ✅ Đóng positions
- ✅ Lấy thông tin symbols

### Phiên bản Real (Sắp tới)
- 🔄 Kết nối trực tiếp với MT5 terminal qua MetaTrader5 Python package
- 🔄 Hỗ trợ pending orders (limit, stop)
- 🔄 Trailing stop
- 🔄 Quản lý multiple accounts

## Yêu cầu hệ thống

### Mock version (hiện tại)
- Python 3.8+
- Chạy được trên mọi hệ điều hành (Linux, macOS, Windows)

### Real version (tương lai)
- Windows hoặc Wine trên Linux
- MetaTrader 5 terminal đã cài đặt
- Python 3.8+ với package MetaTrader5

## Cài đặt

```bash
# Clone repository
git clone https://github.com/kollholl11/mt5-mcp-server.git
cd mt5-mcp-server

# Tạo virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# hoặc: venv\Scripts\activate  # Windows

# Cài đặt dependencies
pip install -r requirements.txt
```

## Sử dụng

### Chạy MCP server

```bash
python src/server.py
```

Server sẽ lắng nghe trên stdio theo chuẩn MCP protocol.

### Cấu hình trong Hermes Agent

Thêm vào `~/.hermes/config.yaml`:

```yaml
mcp:
  servers:
    mt5:
      command: python
      args:
        - /path/to/mt5-mcp-server/src/server.py
      env:
        MT5_MODE: mock  # hoặc "real" khi có MT5 terminal
```

### Sử dụng từ AI agent

Sau khi cấu hình, các tools sau sẽ có sẵn:

```python
# Lấy thông tin tài khoản
mt5_get_account_info()

# Lấy giá hiện tại
mt5_get_price(symbol="XAUUSD")

# Đặt lệnh
mt5_place_order(
    symbol="XAUUSD",
    order_type="BUY",
    volume=0.01,
    sl=2000.0,
    tp=2100.0
)

# Lấy positions
mt5_get_positions()

# Đóng position
mt5_close_position(ticket=12345)
```

## Cấu trúc dự án

```
mt5-mcp-server/
├── src/
│   ├── server.py          # MCP server chính
│   ├── mt5_mock.py        # Mock implementation
│   └── mt5_real.py        # Real MT5 implementation (sắp tới)
├── tests/
│   └── test_server.py     # Unit tests
├── requirements.txt       # Python dependencies
├── README.md
└── LICENSE
```

## Chuyển từ Mock sang Real

Khi đã có môi trường Windows với MT5 terminal:

1. Cài đặt MetaTrader5 package:
```bash
pip install MetaTrader5
```

2. Thay đổi cấu hình:
```yaml
env:
  MT5_MODE: real
  MT5_LOGIN: your_login
  MT5_PASSWORD: your_password
  MT5_SERVER: your_broker_server
```

3. Khởi động lại server - tất cả tools sẽ hoạt động với MT5 thật.

## Đóng góp

Mọi đóng góp đều được chào đón! Vui lòng:
1. Fork repository
2. Tạo feature branch
3. Commit changes
4. Push và tạo Pull Request

## License

MIT License - xem file LICENSE để biết thêm chi tiết.

## Tác giả

Thanh Sơn (kollholl1@gmail.com)

## Ghi chú

Phiên bản mock này được tạo ra để:
- Phát triển và test trên môi trường không có MT5
- Demo và prototype nhanh
- Học cách sử dụng MCP protocol

Để trading thật, cần chuyển sang phiên bản real với MT5 terminal thực sự.

import logging

logger = logging.getLogger(name=__name__)   
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter(
    fmt= "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

handler_1 = logging.StreamHandler()
handler_1.setLevel(logging.INFO)
handler_1.setFormatter(formatter)

handler_2 = logging.FileHandler(filename="app.log", encoding="utf-8")
handler_2.setLevel(logging.WARNING)
handler_2.setFormatter(formatter)

logger.addHandler(handler_1)
logger.addHandler(handler_2)

def process_order(order_id: int, amount: float):
    logger.debug(f"{order_id}, {amount}")
    if amount <= 0:
        logger.error(f"Сумма не можеть быть отрицательной или меньше нуля")
        raise ValueError ("Сумма не может быть меньше или равна нулю")
    if amount > 100_000:
        logger.warning(f"Требуется дополнительная проверка")
    logger.info(f" {order_id}, {amount}, Заказ успешно выполнен")
    result = {
        "order_id": order_id,
        "amount": amount,
        "status": "Complete"
    }
    return result

def get_usd_rate():
    raise ConnectionError

def convert_order_to_rub(amount_usd: float):
    return amount_usd * get_usd_rate()

if __name__ == "__main__":
    try:
        for i in [(1, 5000), (2, 250_000), (3, -100)]:
            print(process_order(*i))
    except ValueError as e:
        logger.exception(f"Поймана ошибка заказа")
        

    


import unittest
from bot import get_response


# اطلاعات آزمایشی FAQ
TEST_FAQ = {
    "price": "قیمت محصول 500 هزار تومان است",
    "shipping": "ارسال 2 تا 3 روز زمان می‌برد",
    "support": "با پشتیبانی تماس بگیرید",
    "installment": "امکان پرداخت اقساطی برای مشتریان فراهم است",
    "return": "برای مرجوع کردن کالا با پشتیبانی تماس بگیرید",
    "warranty": "محصولات شامل ضمانت تعویض هستند.",
    "cash_on_delivery": "امکان پرداخت در محل هنگام تحویل سفارش فراهم است."
}


class TestCustomerSupport(unittest.TestCase):

    def test_price(self):
        result = get_response("قیمت محصول چنده؟", TEST_FAQ)
        self.assertEqual(result, TEST_FAQ["price"])

    def test_shipping(self):
        result = get_response("هزینه ارسال چقدره؟", TEST_FAQ)
        self.assertEqual(result, TEST_FAQ["shipping"])

    def test_installment(self):
        result = get_response("پرداخت اقساطی دارید؟", TEST_FAQ)
        self.assertEqual(result, TEST_FAQ["installment"])

    def test_return(self):
        result = get_response("چطور کالا رو مرجوع کنم؟", TEST_FAQ)
        self.assertEqual(result, TEST_FAQ["return"])

    def test_warranty(self):
        result = get_response("محصول گارانتی داره؟", TEST_FAQ)
        self.assertEqual(result, TEST_FAQ["warranty"])

    def test_cash_on_delivery(self):
        result = get_response("پرداخت در محل دارید؟", TEST_FAQ)
        self.assertEqual(result, TEST_FAQ["cash_on_delivery"])

    def test_support(self):
        result = get_response("چطور با پشتیبانی تماس بگیرم؟", TEST_FAQ)
        self.assertEqual(result, TEST_FAQ["support"])

    def test_unknown_question(self):
        result = get_response("روش نصب محصول چیه؟", TEST_FAQ)
        self.assertEqual(result, "متوجه سؤال شما نشدم")

    def test_empty_message(self):
        result = get_response("   ", TEST_FAQ)
        self.assertEqual(result, "لطفاً سؤال خود را وارد کنید.")


if __name__ == "__main__":
    unittest.main()

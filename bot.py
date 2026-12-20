
# Customer Support Assistant - Bot Logic

import string
from pathlib import Path


# مسیر ذخیره سؤالات ناشناخته
UNKNOWN_FILE = Path(__file__).resolve().parent / "unknown_questions.txt"


# پاکسازی پیام کاربر
def normalize_text(message):
    message = message.strip().lower()
    message = message.replace("ي", "ی")
    message = message.replace("ك", "ک")
    message = message.replace("؟", "")
    message = message.replace("!", "")

    message = message.translate(
        str.maketrans("", "", string.punctuation)
    )

    return message


# بررسی وجود کلمات کلیدی
def contains_keyword(message, keywords):
    for word in keywords:
        if word in message:
            return True

    return False


# ذخیره سؤالات ناشناخته
def save_unknown_question(message):
    try:
        with open(UNKNOWN_FILE, "a", encoding="utf-8") as file:
            file.write(message + "\n")

    except OSError as error:
        print(f"Error saving unknown question: {error}")


# تشخیص پاسخ مناسب
def get_response(message, faq):

    message = normalize_text(message)

    if not message:
        return "لطفاً سؤال خود را وارد کنید."

    # پرداخت اقساطی
    if contains_keyword(message, ["قسط", "اقساط"]):
        return faq["installment"]

    # مرجوعی کالا
    elif contains_keyword(message, ["مرجوع", "برگشت", "عودت"]):
        return faq["return"]

    # ضمانت و تعویض کالا
    elif contains_keyword(message, ["گارانتی", "ضمانت", "تعویض", "تضمین"]):
        return faq["warranty"]

    # پرداخت هنگام تحویل کالا
    elif (
        contains_keyword(message, ["پرداخت", "پول"])
        and contains_keyword(message, ["محل", "تحویل", "دریافت"])
    ):
        return faq["cash_on_delivery"]

    # هزینه ارسال
    elif (
        contains_keyword(message, ["قیمت", "هزینه", "مبلغ", "پرداخت"])
        and contains_keyword(message, ["ارسال", "سفارش", "بسته", "خرید", "مرسوله"])
    ):
        return faq["shipping"]

    # قیمت محصول
    elif (
        contains_keyword(message, ["قیمت", "هزینه", "مبلغ"])
        or (
            "پرداخت" in message
            and contains_keyword(message, ["قیمت", "مبلغ"])
        )
    ):
        return faq["price"]

    # سؤال‌های عمومی درباره ارسال
    elif contains_keyword(
        message, ["ارسال", "سفارش", "بسته", "خرید", "مرسوله"]
    ):
        return faq["shipping"]

    # پشتیبانی
    elif contains_keyword(message, ["پشتیبانی", "تماس"]):
        return faq["support"]

    # سؤال ناشناخته
    else:
        save_unknown_question(message)
        return "متوجه سؤال شما نشدم"

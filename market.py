import pandas as pd
import pywhatkit as kit
import pyautogui
import time

# =========================
# LOAD CUSTOMER DATA
# =========================
df = pd.read_excel("C:/Users/satya/PySpaak/Z_RESTURANTS/Final_Arya_Samaj_Resturants.xlsx")


# =========================
# MORNING MESSAGE
# =========================
custom_message = """

We are *VEGETO* 🥬🥔
Your trusted fresh vegetable supplier for restaurants, cafes, hotels & food businesses.

We provide:
✅ Fresh Daily Vegetables
✅ Wholesale Market Rates
✅ Hygienic & Quality Checked Products
✅ Fast & Reliable Delivery
✅ Bulk Supply for Restaurants & Cafes

📋 Today’s Fresh Rates:

🥬 Cabbage – ₹10/kg
🫑 Capsicum – ₹16/kg
🍅 Tomato – ₹20/kg
🥒 Cucumber – ₹15/kg
🌶 Green Chilli – ₹40/kg
🍋 Lemon – ₹70/kg

🚚 Order now till 11:00 PM
to confirm your delivery

for tomorrow morning between 7:00 AM – 10:00 AM.

🛒 Order directly from our website:
fresh-fields.store.shoopy.in/

Visit the link to check all products, latest prices & place your order easily online ✅

Thank you 🙏
*VEGETO* – Fresh & Reliable Vegetable Supply

"""


# =========================
# SETTINGS
# =========================
batch_size = 10

# Different waiting times after each batch
batch_waits = [60, 120, 180,60]
# 180 sec = 3 min
# 300 sec = 5 min
# 360 sec = 6 min


# =========================
# SEND IN BATCHES
# =========================
for start in range(0, len(df), batch_size):

    batch = df.iloc[start:start + batch_size]

    print(f"\nSending batch starting from row {start}...\n")

    for index, row in batch.iterrows():

        name = row['name']
        name = name.title()

        phone = str(row['phone']).strip()

        message = f"""
Hello {name} 👋

{custom_message}
"""

        # Open WhatsApp
        kit.sendwhatmsg_instantly(
            f"+91{phone}",
            message,
            wait_time=13,
            tab_close=True
        )

        # Wait for loading
        time.sleep(2)

        # Click SEND button
        pyautogui.click(2797, 1618)

        print(f"Message sent to {name}")

        # Small delay between customers
        time.sleep(1)

    # =========================
    # WAIT AFTER EACH BATCH
    # =========================
    batch_number = start // batch_size

    if batch_number < len(batch_waits):

        wait_time = batch_waits[batch_number]

        print(f"\nWaiting {wait_time // 60} minutes before next batch...\n")

        time.sleep(wait_time)

print("\nAll morning messages sent successfully! 🚚🥬")

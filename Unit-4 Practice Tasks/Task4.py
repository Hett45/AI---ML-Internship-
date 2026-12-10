"""
Task 4. Bill with default GST
Write bill(price, qty, gst=18) that returns the final amount (subtotal plus GST). Predict first, then run: bill(250, 1), bill(250, 2, gst=5) and bill(100, 3, 12).
"""

def bill(price, qty, gst=18):
    subtotal = price * qty
    gst_amount = subtotal * gst / 100
    final_amount = subtotal + gst_amount

    return final_amount

print("Bill 1:", bill(250, 1))
print("Bill 2:", bill(250, 2, gst=5))
print("Bill 3:", bill(100, 3, 12))


import qrcode

# Step 1: Take inputs from the user
upi_id = input("Enter your UPI ID: ")
recipient_name = input("Enter recipient name: ")
amount = input("Enter amount: ")
message = input("Enter payment message: ")

# Step 2: Create UPI payment URLs
# UPI URL format: upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=INR&tn=Message

phonepe_url = f'upi://pay?pa={upi_id}&pn={recipient_name}&am={amount}&cu=INR&tn={message}'
paytm_url = f'upi://pay?pa={upi_id}&pn={recipient_name}&am={amount}&cu=INR&tn={message}'
google_pay_url = f'upi://pay?pa={upi_id}&pn={recipient_name}&am={amount}&cu=INR&tn={message}'

# Step 3: Generate QR codes
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

# Step 4: Save QR codes to image files
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
google_pay_qr.save('google_pay_qr.png')

# Step 5: Display the QR codes
phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()

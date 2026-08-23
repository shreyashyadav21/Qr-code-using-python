# before starting the code , go installl the qr code module by typing pip install qrcode
# install another module called pillow by typing pip install pillow

import qrcode
upi_id = input("Enter your UPI ID:")# enter your UPI ID

#upi://pay?pa=UPI_ID&pn=NAME&pn=NAME&cu=currency&tn=Message

#defining the payment URL based on the UPI ID 
# we can modify the payment url based on our requrements


phone_url=f'upi://pay?pa={upi_id}'#used as base url for generating the qr code
google_pay_url=f'upi://pay?pa={upi_id}'

#create QR code
phone_qr=qrcode.make(phone_url)
google_pay_qr=qrcode.make(google_pay_url)

#display the qr code using pillow module
phone_qr.show()
google_pay_qr.show()


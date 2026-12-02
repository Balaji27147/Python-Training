name = input("enter the name:")
desigination =input("enter the desigination of the employee:")
bpay = int(input("enter the emplyee basic pay:"))
DA=bpay*10/100
print(DA)
TA=bpay*10/100
print(TA)
HRA=bpay*15/100
print(HRA)
MA=bpay*5/100
print(MA)
PF=(bpay*3/100)
print(PF)
MI= (bpay*10/100)
print(MI)
detection = PF+MI
gpay=bpay+(DA+TA+HRA+MA)
print(gpay)
Net_pay=gpay-detection
print(Net_pay)


           

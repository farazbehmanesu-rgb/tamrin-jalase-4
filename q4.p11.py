buy_price = [100,200,150,400]
sell_price = [130,250,190,500]
nahaei = []
for i in range(len(buy_price)):
     nahaei.append(sell_price[i] - buy_price[i])
print (nahaei)

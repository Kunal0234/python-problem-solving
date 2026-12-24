# l1 = [1,2,3,7]
# l2=[]
# for i in range(len(l1)-1,-1,-1):
#     l2.append(l1[i])

# print(l2)
# # here len(l1) => 4 but range iterates over index starting from 0 


# l1= [2,7,11,15]
# target = 9

def max_profit(prices):
    min_price = float('inf')
    max_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price

        profit = price - min_price

        if profit > max_profit:
            max_profit = profit

    return max_profit


prices = [7, 1, 5, 3, 6, 4]

print(max_profit(prices))
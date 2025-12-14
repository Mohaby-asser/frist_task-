# 1. Transform and Clean Data
# products = [" LAPTOP ", "phone ", " Tablet", "CAMERA "]
# cleaned = list(map(lambda p: p.strip().title(), products))
# Output: ['Laptop', 'Phone', 'Tablet', 'Camera']

# 2. Convert Celsius → Fahrenheit
# celsius = [0, 10, 20, 30, 40]
# fahrenheit = list(map(lambda c: (9/5)*c + 32, celsius))
#   Output: [32.0, 50.0, 68.0, 86.0, 104.0]

# 3. Square then Add 10
# nums = [1, 2, 3, 4, 5] 
# result = list(map(lambda x: x**2 + 10, nums))
#   Output: [11, 14, 19, 26, 35]

# 4. Extract First & Last Characters
# words = ["python", "lambda", "programming", "map", "function"]
# pairs = list(map(lambda w: (w[0], w[-1]), words))
#   Output: [('p','n'),('l','a'),('p','g'),('m','p'),('f','n')]

# 5. Increase Marks by 5% + Round
# marks = [[45, 80, 70], [90, 60, 100], [88, 76, 92]] 
# updated = list(map(lambda row: list(map(lambda x: round(x*1.05), row)), marks))
#   Output: [[47, 84, 74], [95, 63, 105], [92, 80, 97]]

# 6. Normalize numbers between 0 and 1
# nums = [10, 20, 30, 40, 50]
# min_n = min(nums)
# max_n = max(nums)
# normalized = list(map(lambda x: (x - min_n) / (max_n - min_n), nums))
#   Output: [0.0, 0.25, 0.5, 0.75, 1.0]

# 7. Word lengths in sentences (nested map)
# sentences = [ "I love programming", "Python is awesome", "Map and lambda are useful" ] 
# result = list(map(lambda s: list(map(lambda w: len(w), s.split())), sentences))
#  Output: [[1,4,11],[6,2,7],[3,3,6,3,6]]

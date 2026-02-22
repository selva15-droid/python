import statistics
from datetime import date, time, datetime, timedelta
data1 = [10, 20, 30, 40, 50]
data2 = [1, 2, 3, 4, 5, 6]
data3 = [2, 4, 4, 6, 8, 8, 8, 10]
data4 = [5, 10, 15, 20, 25]
data5 = [40, 60, 80]
data6 = [2, 8]
data7 = [10, 20, 30, 40]
data8 = [10,20,30,40,50,60,70,80,90,100]
print(statistics.mean(data1))
print( statistics.median(data2))
print(statistics.mode(data3))
print(statistics.variance(data4))
print( statistics.stdev(data1))
print( statistics.harmonic_mean(data5))
print( statistics.geometric_mean(data6))
print( statistics.median_low(data7))
print(statistics.median_high(data7))
print( statistics.median_grouped(data8))

today = date.today()
now = datetime.now()
print( today)
print(now.time())
independence_day = date(1947, 8, 15)
print( independence_day)
custom_time = time(21, 30)
print( custom_time)
formatted_date = now.strftime("%A, %B %d, %Y")
print( formatted_date)
print( today + timedelta(days=100))
print( today - timedelta(days=7))
jan1_2024 = date(2024, 1, 1)
print( (today - jan1_2024).days)

print( today.year)

jan1_2000 = date(2000, 1, 1)
print( jan1_2000.strftime("%A"))

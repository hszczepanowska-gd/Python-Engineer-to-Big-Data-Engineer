from pyspark import SparkConf, SparkContext

conf = SparkConf().setMaster("local").setAppName("FriendsByAge")
sc = SparkContext(conf = conf)

def parseLine(line):
    fields = line.split(',')
    customerID = int(fields[0])
    spent = float(fields[2])
    return (customerID, spent)

lines = sc.textFile("/Users/hszczepanowska/Documents/SparkCourse/customer-orders.csv")
rdd = lines.map(parseLine)
totalSpentByCustomer = rdd.reduceByKey(lambda x, y: x + y)
sortedSpentByCustomer = totalSpentByCustomer.map(lambda x: (x[1], x[0])).sortByKey()
results = sortedSpentByCustomer.collect()

for result in results:
    print("Customer ID: " + str(result[1]) + ", Total Spent: $" + str(result[0]))

import time
def linear(n):
    sum = 0
    iteration = 0
    start = time.time()
    for i in range(n):
        iteration += 1
        sum += i   
    end =time.time()
    print(f"when input = {n} iteration {iteration} time taken:{end - start}")
linear(2)
linear(5000)
linear(40000)
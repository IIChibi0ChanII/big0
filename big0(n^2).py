import time
def exponential(n):
    sum = 0
    iteration = 0
    start = time.time()
    for i in range(1, n+1):
        for j in range(1, n+1):
            iteration+=1
            sum+=1
    end =time.time()
    print(f"when input = {n} iteration {iteration} time taken:{end - start}")
exponential(2)
exponential(500)
exponential(40000)
import time
def constant(n):
    iteration = 0
    start = time.time()
    sum = n * (n+1) / 2
    end =time.time()
    iteration += 1
    print(f"when input = {n} iteration {iteration} time taken:{end - start}")
constant(2)
constant(5000)
constant(4000000000)
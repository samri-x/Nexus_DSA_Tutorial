if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))

    maxx = arr[0]
    runner_up = arr[0]
    for i in range(len(arr)):
        if arr[i] > maxx:
            maxx = arr[i]
    runner_up = -101   
    for i in range(len(arr)):
        if arr[i] < maxx and arr[i] > runner_up:
            runner_up = arr[i]
    print(runner_up)

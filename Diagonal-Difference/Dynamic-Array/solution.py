def dynamicArray(n, queries):
    arr = [[] for _ in range(n)]
    lastAnswer = 0
    answers = []

    for t, x, y in queries:
        idx = (x ^ lastAnswer) % n

        if t == 1:
            arr[idx].append(y)
        else:
            lastAnswer = arr[idx][y % len(arr[idx])]
            answers.append(lastAnswer)

    return answers


if __name__ == '__main__':
    n, q = map(int, input().split())

    queries = []
    for _ in range(q):
        queries.append(list(map(int, input().split())))

    result = dynamicArray(n, queries)
    print('\n'.join(map(str, result)))

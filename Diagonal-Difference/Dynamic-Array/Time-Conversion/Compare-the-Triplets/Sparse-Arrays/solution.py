def matchingStrings(stringList, queries):
    frequency = {}

    for string in stringList:
        frequency[string] = frequency.get(string, 0) + 1

    return [frequency.get(query, 0) for query in queries]


if __name__ == '__main__':
    n = int(input().strip())
    stringList = [input().strip() for _ in range(n)]

    q = int(input().strip())
    queries = [input().strip() for _ in range(q)]

    result = matchingStrings(stringList, queries)
    print('\n'.join(map(str, result)))

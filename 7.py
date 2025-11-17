N, K, M = map(int, input('Введите значения: ').split())
if K == M:
    print(0)
else:
    if M > K: # по часовой
        way1 = M-K
    else:
        way1 = M-K+N

    if K>M:
        way2 = K-M
    else:
        way2 = K-M+N


    minway=min(way1, way2)

    print(minway-1)

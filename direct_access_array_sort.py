"""
contraints
1. 다루는 값을 고유하며, 음수가 아닌 정수

algorithm
1. 배열에서 최대값을 찾는다 O(n)
2. 최대값을 이용해 Direct Access Array를 만든다 O(u)
3. Direct Access Array에 배열X의 원소를 삽입
4. Direct Access Array를 순회하며, None이 아닌 값을 X에 삽입
5. 4번 완료 후 반환
"""


def direct_access_array_sort(X):
    u = max([x for x in X])
    direct_access_array = [None] * (u + 1)

    for x in X:
        direct_access_array[x] = x

    i = 0  # index for X
    for x in direct_access_array:
        if x is not None:
            X[i] = x
            i += 1

    return X


A = [5, 2, 7, 0, 4]
print(direct_access_array_sort(A))

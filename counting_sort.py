"""
constrains
1. 다루는 값은 0이 아닌 양수
2. 중복되는 값은 다음 2가지 방법 중 하나로 구현
    - chainig
    - counting(?) TODO: 명칭을 정확하게 알아보자
3. 안전한 상태를 유지

chaining algorithm
1. 배열에서 최대값을 찾는다 O(n)
2. 최대값을 이용해 Direct Access Array를 생성 O(u)
3. Direct Access Array는 이중 리스트이며, 중복되는 값은 리스트에 적재
4. Direct Access Array를 순회하며, 입력 배열 X에 순차적으로 할당
5. 배열 X 반환

accumulative sum algorithm
1. 배열에서 최대값을 찾는다
2. 최대값을 이용해 Direct Access Array를 생성
3. Direct Access Array에 각 원소별로 1 누적 (개수를 세는것)
4. Direct Access Array에서 각 인덱스는 이전 인덱스 값을 누적 (특정 인덱스까지 원소 개수를 누적, 삽입할 위치를 나타냄)
5. X를 반전시킨 배열을 순회 (안전한 상태를 유지하기 위해, 중복된 원소를 삽입시 처음 원소가 뒤에 삽입됨. 고로 뒤에서부터 원소를 삽입해줘야함.)
6. 원소를 삽입후, Direct Access Array에서 해당 원소 인덱스에 있는 값을 1 감소 (중복되는 값은 삽입할 곳을 앞으로 조절)
"""


def counting_sort_chainig(X):
    u = max([x for x in X])  # O(n)
    direct_access_array = [[] for _ in range(u + 1)]  # O(u)

    for x in X:  # O(n)
        direct_access_array[x].append(x)

    i = 0  # index for X
    for bucket in direct_access_array:  # O(u)
        if bucket:
            for x in bucket:
                X[i] = x
                i += 1

    return X


def counting_sort_accumulative_sum(X):
    u = max([x for x in X])  # O(n)
    direct_access_array = [[0] for _ in range(u + 1)]  # O(u)

    for x in X:
        direct_access_array[x][0] += 1

    for i in range(1, len(direct_access_array)):
        direct_access_array[i][0] += direct_access_array[i - 1][0]

    for x in list(reversed(X)):  # list를 이용해 복사본을 만들어주야 한다
        X[direct_access_array[x][0] - 1] = x
        direct_access_array[x][0] -= 1

    return X


X = [4, 1, 3, 4, 1, 2]
Y = X.copy()
print(counting_sort_chainig(X))
print(counting_sort_accumulative_sum(Y))

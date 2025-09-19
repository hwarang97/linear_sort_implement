"""
algorithm
1. 배열X 원소 개수 n을 구한다
2. 최댓값 u를 구한다
3. u, n를 이용해 몇 digit으로 표현할 것인지 c에 저장한다
4. n를 이용해 Direct Access Array를 생성하며, 임의로 만든 Object로 초기화한다 (클래스는 X의 원소를 담는 그릇)
5. Direct Access Array에 원소를 삽입
6. 삽입하면서 일의 자리부터 하나씩 Object의 digit 속성에 추가, 원본값은 item에 추가
7. Direct Access Array는 순회하면서 digit을 counting_sort를 통해 정렬한다.
8. 7번 작업은 c만큼 반복하며, 반복시 자리수를 하나씩 증가시킨다.
9. 정렬된 순서대로 X에 할당한다.
10. X를 반환한다.
"""


def counting_sort(X, c):
    u = max([x.digit[c] for x in X])  # O(n)
    direct_access_array = [[] for _ in range(u + 1)]  # O(u)

    for x in X:  # O(n)
        direct_access_array[x.digit[c]].append(x)

    i = 0  # index for X
    for bucket in direct_access_array:  # O(u)
        if bucket:
            for x in bucket:
                X[i] = x
                i += 1


def radix_sort(X):
    n = len(X)
    u = max([x for x in X])
    c = (u.bit_length() // n.bit_length()) + 1

    class Object:
        pass

    # direct_access_array = [Object()] * n # create repeted object not new object (문법때문에 에러 발생)
    direct_access_array = [Object() for _ in range(n)]

    print(X)

    for i, x in enumerate(X):
        direct_access_array[i].item = x
        direct_access_array[i].digit = []

        for _ in range(c):
            quotient, remainder = divmod(x, n)
            direct_access_array[i].digit.append(remainder)
            x = quotient

        if i:
            print(
                f"prev: {direct_access_array[i-1].digit}, cur: {direct_access_array[i].digit}"
            )

    for i in range(c):
        counting_sort(
            direct_access_array, i
        )  # object들을 digit[c]를 기준으로 정렬해주도록 새로 만들 필요가 있어

    i = 0  # index for X
    for i in range(n):
        X[i] = direct_access_array[i].item

    return X


X = [170, 45, 75, 90, 802, 24, 2, 66]
print(radix_sort(X))

def solution(phone_book):
    # 1. 해시 셋(Hash Set)을 만들어 전화번호부를 저장합니다.
    hash_set = set(phone_book)

    # 2. phone_book을 다시 순회합니다.
    for number in phone_book:
        # 3. 각 전화번호의 모든 접두어를 만듭니다.
        # 접두어의 길이는 1부터 number의 길이-1까지입니다.
        for i in range(1, len(number)):
            prefix = number[:i]

            # 4. 생성된 접두어가 해시 셋에 있는지 확인합니다.
            if prefix in hash_set:
                return False  # 접두어 관계가 있으므로 False 반환

    return True  # 모든 경우를 확인했지만 접두어 관계가 없으므로 True 반환

print(solution(["119", "97674223", "1195524421"]))  # 기대값: False
print(solution(["123", "456", "789"]))  # 기대값: True
print(solution(["123", "1234", "1235", "567"]))  # 기대값: False

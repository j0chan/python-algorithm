# 배열의 평균값
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120817
# 알고리즘: 기초
# 작성자: dolphin
# 작성일: 2026. 12. 01. 16:08:53

def solution(numbers):
    answer = 0
    for i in numbers:
        answer += i
        
    answer /= len(numbers)
    return answer
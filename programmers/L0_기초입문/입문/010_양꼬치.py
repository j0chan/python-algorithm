# 양꼬치
# 프로그래머스 L0 (기초·입문)
# 문제 링크: https://school.programmers.co.kr/learn/courses/30/lessons/120830
# 알고리즘: 기초
# 작성자: dolphin
# 작성일: 2026. 12. 01. 15:59:40

def solution(n, k):
    return n * 12000 + max(0, k - n // 10) * 2000
def solution(numbers, target):
  # 순서를 바꾸지 않고 더하거나 뺌
  # 각 요소 순회하면서 +버전, -버전 해서 target과 같으면 카운트 +1
  answer = 0

  def dfs(i, total):
    nonlocal answer
    if i == len(numbers):
      if total == target:
        answer += 1
      return

    dfs(i + 1, total + numbers[i])
    dfs(i + 1, total - numbers[i])

  dfs(0, 0)
  return answer
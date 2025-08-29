def bubble_sort(arr):
    """
    冒泡排序算法
    时间复杂度: O(n²)
    空间复杂度: O(1)
    
    Args:
        arr: 需要排序的列表
    
    Returns:
        排序后的列表
    """
    n = len(arr)
    
    # 遍历所有数组元素
    for i in range(n):
        # 标记此轮是否发生交换
        swapped = False
        
        # 最后i个元素已经在正确位置，无需比较
        for j in range(0, n - i - 1):
            # 如果当前元素大于下一个元素，则交换它们
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # 如果没有发生交换，说明数组已经有序，可以提前退出
        if not swapped:
            break
    
    return arr


def bubble_sort_optimized(arr):
    """
    优化版冒泡排序
    记录最后一次交换的位置，下一轮只需要比较到该位置
    """
    n = len(arr)
    last_exchange = n - 1
    
    for i in range(n):
        # 记录此轮最后一次交换的位置
        current_exchange = 0
        
        for j in range(last_exchange):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                current_exchange = j
        
        # 更新下一轮需要比较的边界
        last_exchange = current_exchange
        
        # 如果没有发生交换，说明数组已经有序
        if current_exchange == 0:
            break
    
    return arr


# 测试代码
if __name__ == "__main__":
    # 测试用例
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 4, 6, 1, 3],
        [1],
        [],
        [3, 3, 3, 3],
        [9, 8, 7, 6, 5, 4, 3, 2, 1]
    ]
    
    print("冒泡排序测试:")
    print("=" * 50)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"测试用例 {i}: {test_case}")
        
        # 复制列表进行排序
        arr_copy = test_case.copy()
        sorted_arr = bubble_sort(arr_copy)
        
        print(f"排序结果: {sorted_arr}")
        print("-" * 30)
    
    print("\n优化版冒泡排序测试:")
    print("=" * 50)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"测试用例 {i}: {test_case}")
        
        # 复制列表进行排序
        arr_copy = test_case.copy()
        sorted_arr = bubble_sort_optimized(arr_copy)
        
        print(f"排序结果: {sorted_arr}")
        print("-" * 30)
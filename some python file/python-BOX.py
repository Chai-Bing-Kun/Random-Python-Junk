#这是我的工具箱，内涵多种函数
import sys
import random
import time
import math
import hashlib

def merge_sorted_lists(a, b):#合并两个无序列表并返回一个有序列表merge_sorted_lists([3, 1, 4], [2, 5]) -> [1, 2, 3, 4, 5]
    c = []
    i = 0
    j = 0
    a=sorted(a)
    b=sorted(b)
    # 双指针合并两个有序列表
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            c.append(a[i])
            i += 1
        else:
            c.append(b[j])
            j += 1

    # 把剩下没加完的元素直接追加到末尾
    c += a[i:]
    c += b[j:]

    return c
def test_func(x, y, k):#这是一个测试函数，测试随机数生成的效率;x:随机次数y:上限数字k:返回值k==1返回总时间，k==2返回总次数，k==3返回总次数、总时间、平均时间
    n=0
    tmin=time.time()
    i=1
    while n!=x:
        a=random.randint(1, y)
        t1=time.time()
        b=random.randint(1, y)
        while b!=a:
            b=random.randint(1, y)
            i+=1
        t2=time.time()
        n+=1
        percent = n * 100 // x  # 整数百分比，不显示小数
        sys.stdout.write("\r计算进度：" + str(percent) + "%")
        sys.stdout.flush()
    tmax=time.time()
    print()
    if k==1:
        return(abs(tmax-tmin))
    elif k==2:
        return(i)
    elif k==3:
        return(i,abs(tmax-tmin))
    else:
        return("k只能是1、2、3、4中的一个")
def pi_list(bit):#圆周率简单计算，效率较低，适合小位数的计算
    pi = 0.0
    sign = 1
    denominator = 1
    
    total = 200000   # 你可以改成 10000000
    start_time = time.time()
    refresh_gap = 2000

    for n in range(1, total + 1):
        pi += sign / denominator
        sign = -sign
        denominator += 2
        
        if n % refresh_gap == 0:
            percent = n * 100 // total
            used_time = time.time() - start_time
            
            if percent > 0:
                left_time = (used_time / (percent/100)) - used_time
            else:
                left_time = 0

            show_str = "\r计算进度：" + str(percent) + "%  预计剩余：" + str(int(left_time)) + "秒"
            sys.stdout.write(show_str)
            sys.stdout.flush()

    print()
    pi = pi * 4
    s = str(pi).replace(".", "")
    
    res = []
    # 修复在这里：最多只能取到字符串的长度，不会报错
    max_get = min(bit, len(s))  
    for i in range(max_get):
        res.append(int(s[i]))
    
    return res
def high_pi_list(need_bit, show_progress=True):#圆周率完全体计算，马青公式
    # 保存原来的限制
    old_limit = sys.get_int_max_str_digits()
    # 临时解除限制
    sys.set_int_max_str_digits(0)
    
    
    # 马青公式 纯整数高精度圆周率，无浮点误差
    scale = 10 ** (need_bit + 2)

    def arctan(x):
        result = scale // x
        x_sq = x * x
        divisor = 1
        sign = -1
        term = result
        while term > 0:
            term = term // x_sq
            divisor += 2
            result += sign * (term // divisor)
            sign = -sign
        return result

    total_iter = need_bit + 10
    start_time = time.time()

    for k in range(1, total_iter + 1):
        pi_val = 16 * arctan(5) - 4 * arctan(239)

        # 只有 show_progress=True 时才显示进度
        if show_progress:
            percent = k * 100 // total_iter
            used = time.time() - start_time
            
            if percent > 0:
                left = int((used / percent * 100) - used)
            else:
                left = 0

            show = "\r计算进度：" + str(percent) + "%  预计剩余：" + str(left) + "秒"
            sys.stdout.write(show)
            sys.stdout.flush()

    # 只在显示进度时才换行
    if show_progress:
        print()
        
    pi_str = str(pi_val)
    # 补前导0，保证格式正确
    while len(pi_str) < need_bit + 1:
        pi_str = "0" + pi_str

    pi_str = pi_str[0] + "." + pi_str[1:]
    pi_str = pi_str.replace(".", "")

    res = []
    take_len = min(need_bit, len(pi_str))
    for i in range(take_len):
        res.append(int(pi_str[i]))
    
    # 函数末尾：恢复原本的限制，关闭临时功能
    sys.set_int_max_str_digits(old_limit)
    
    # ------------------- 测试调用 -------------------
# 默认模式：显示进度 + 百分比 + 剩余时间
#print(high_pi_list(100))
# 静默模式：不显示任何过程，只输出结果
#print(high_pi_list(10000, show_progress=False))
    return res
def generate_pwd(p1, p2, p3):
    # 拼接三个参数
    text = f"{p1}|{p2}|{p3}"
    
    # 计算哈希（保证唯一对应）
    hash_obj = hashlib.sha256(text.encode("utf-8"))
    hex_str = hash_obj.hexdigest()
    
    # 密码可用字符
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*_"
    
    # 生成16位固定密码
    pwd = ""
    for i in range(16):
        num = int(hex_str[i*2 : i*2+2], 16)
        pwd += chars[num % len(chars)]
    
    return pwd
print(generate_pwd("1", "2", "3"))
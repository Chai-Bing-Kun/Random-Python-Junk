import hashlib

def generate_pwd(p1, p2, p3):#根据三个参数生成一个16位的密码，保证同样的输入总是得到同样的输出,和网站中的输出逻辑是一样的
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
a=input("请输入第一个参数：")
b=input("请输入第二个参数：")
c=input("请输入第三个参数：")
print(generate_pwd(a, b, c))
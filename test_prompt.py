from src.prompts import load_school_info

content = load_school_info()
print("=== 资料读取成功 ===")
print(f"总字符数：{len(content)}")
print("前300字预览：")
print(content[:300])

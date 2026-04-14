import json
import re
import os

# 定义章节映射
chapters = {
    5: "黎曼积分（Darboux和）",
    6: "度量空间",
    7: "N维微分（基础版）",
    8: "Lebesgue积分基础",
    9: "级数理论"
}

# 创建输出目录
output_dir = "/Users/sunshaun/Library/CloudStorage/OneDrive-CUHK-Shenzhen/Aaaab-y2term1/RAnaly-2512k2/Phase2/math_content"
os.makedirs(output_dir, exist_ok=True)

# 读取Notebook文件
with open('/Users/sunshaun/Library/CloudStorage/OneDrive-CUHK-Shenzhen/Aaaab-y2term1/RAnaly-2512k2/Phase2/RealAnalysis_Phase2.ipynb', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 提取各章节内容
chapter_contents = {}

for chapter_num in chapters:
    chapter_contents[chapter_num] = []
    collecting = False
    
    for cell in data['cells']:
        if cell['cell_type'] == 'markdown':
            source = ''.join(cell['source'])
            if f'## 📖 第{chapter_num}章' in source:
                collecting = True
                chapter_contents[chapter_num].append(cell)
            elif chapter_num < 9 and f'## 📖 第{chapter_num+1}章' in source:
                collecting = False
            elif collecting:
                chapter_contents[chapter_num].append(cell)
        elif cell['cell_type'] == 'code' and collecting:
            chapter_contents[chapter_num].append(cell)

# 处理数学内容
for chapter_num, cells in chapter_contents.items():
    if not cells:
        continue
    
    chapter_title = chapters[chapter_num]
    markdown_content = f"# 第{chapter_num}章：{chapter_title}\n\n"
    
    # 提取数学定义、定理、引理、备注等
    definitions = []
    theorems = []
    lemmas = []
    remarks = []
    proofs = []
    
    for cell in cells:
        if cell['cell_type'] == 'markdown':
            source = ''.join(cell['source'])
            markdown_content += source + '\n\n'
            
            # 提取定义
            def_matches = re.findall(r'\*\*定义\*\*.*?\n', source)
            if def_matches:
                definitions.extend(def_matches)
            
            # 提取定理
            thm_matches = re.findall(r'\*\*定理\*\*.*?\n', source)
            if thm_matches:
                theorems.extend(thm_matches)
            
            # 提取引理
            lem_matches = re.findall(r'\*\*引理\*\*.*?\n', source)
            if lem_matches:
                lemmas.extend(lem_matches)
            
            # 提取备注
            rem_matches = re.findall(r'\*\*备注\*\*.*?\n', source)
            if rem_matches:
                remarks.extend(rem_matches)
        elif cell['cell_type'] == 'code':
            source = ''.join(cell['source'])
            # 只保留文档字符串和重要的数学代码
            docstring = re.findall(r'"""(.*?)"""', source, re.DOTALL)
            if docstring:
                markdown_content += '```python\n' + docstring[0] + '\n```\n\n'
    
    # 写入章节文件
    filename = f"{output_dir}/第{chapter_num}章_{chapter_title.replace('（', '_').replace('）', '')}.md"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print(f"已生成第{chapter_num}章的Markdown文件: {filename}")

# 生成学习总结
print("\n=== 数学内容提取完成 ===")
print(f"共生成 {len(chapter_contents)} 个章节的Markdown文件")
print(f"输出目录: {output_dir}")

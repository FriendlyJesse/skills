import os
import re
from pathlib import Path

def transform_yuque_to_obsidian(content):
    """
    核心转换逻辑：利用正则批量修复 HTML 污染和非标语法
    """
    # 1. 处理 <code>**text**</code> -> `text`
    content = re.sub(r'<code>\*\*(.*?)\*\*</code>', r'`\1`', content)
    
    # 2. 处理 <code>text</code> -> `text`
    content = re.sub(r'<code>(.*?)</code>', r'`\1`', content)
    
    # 3. 转换提示块 :::info -> > [!info]
    # 支持 info, warning, danger, tips, success, note 等
    def callout_replacer(match):
        type_name = match.group(1).lower()
        # 兼容性转换：语雀的 tips 对应 Obsidian 的 tip
        if type_name == 'tips': type_name = 'tip'
        return f'> [!{type_name}]'
    
    content = re.sub(r'^:::(info|warning|danger|tips|success|note|error)', callout_replacer, content, flags=re.MULTILINE | re.IGNORECASE)
    
    # 4. 移除提示块末尾的 :::
    # 匹配单独占一行的 :::
    content = re.sub(r'^\s*:::\s*$', '', content, flags=re.MULTILINE)

    # 5. 清理多余的 HTML 换行符（可选）
    content = content.replace('<br />', '\n').replace('<br>', '\n')
    
    return content

def process_vault(vault_path):
    """
    递归遍历目录并处理所有 .md 文件
    """
    path = Path(vault_path)
    if not path.exists():
        print(f"Error: Path {vault_path} does not exist.")
        return

    count = 0
    for md_file in path.rglob('*.md'):
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                original_content = f.read()
            
            new_content = transform_yuque_to_obsidian(original_content)
            
            if original_content != new_content:
                with open(md_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"✅ Fixed: {md_file.relative_to(path)}")
                count += 1
        except Exception as e:
            print(f"❌ Failed to process {md_file}: {e}")

    print(f"\n--- 任务完成 ---")
    print(f"共扫描文件: {len(list(path.rglob('*.md')))}")
    print(f"已修复文件: {count}")

if __name__ == "__main__":
    # 作为脚本独立运行时，默认处理当前目录下的 your_notes 文件夹
    # OpenCode 调用时可以传入指定的目录参数
    import sys
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "./your_notes"
    process_vault(target_dir)
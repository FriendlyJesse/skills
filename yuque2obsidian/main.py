import os
import re
from pathlib import Path

def transform_yuque_to_obsidian(content):
    # 1. 递归移除 <font> 标签（处理嵌套情况）
    # 匹配 <font ...>内容</font> 并替换为 "内容"
    while re.search(r'<font[^>]*>(.*?)</font>', content, flags=re.DOTALL):
        content = re.sub(r'<font[^>]*>(.*?)</font>', r'\1', content, flags=re.DOTALL)

    # 2. 移除 <span> 标签
    while re.search(r'<span[^>]*>(.*?)</span>', content, flags=re.DOTALL):
        content = re.sub(r'<span[^>]*>(.*?)</span>', r'\1', content, flags=re.DOTALL)

    # 3. 修复不规范的空格（语雀导出的多余全角/半角不换行空格）
    content = content.replace('\u00a0', ' ') # 替换 U+00A0 (Non-breaking space)
    content = content.replace('&nbsp;', ' ')

    # 4. 修复之前提到的 <code>** 结构
    content = re.sub(r'<code>\*\*(.*?)\*\*</code>', r'`\1`', content)
    content = re.sub(r'<code>(.*?)</code>', r'`\1`', content)

    # 5. 转换提示块 (Callouts)
    def callout_replacer(match):
        t = match.group(1).lower()
        if t == 'tips': t = 'tip'
        return f'> [!{t}]'
    
    content = re.sub(r'^:::(info|warning|danger|tips|success|note|error)', callout_replacer, content, flags=re.MULTILINE | re.IGNORECASE)
    content = re.sub(r'^\s*:::\s*$', '', content, flags=re.MULTILINE)

    # 6. 最后的清理：移除残留的 HTML 换行
    content = content.replace('<br />', '\n').replace('<br>', '\n')

    return content

def process_vault(vault_path):
    path = Path(vault_path)
    count = 0
    for md_file in path.rglob('*.md'):
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                old_text = f.read()
            
            new_text = transform_yuque_to_obsidian(old_text)
            
            if old_text != new_text:
                with open(md_file, 'w', encoding='utf-8') as f:
                    f.write(new_text)
                print(f"✨ 已净化: {md_file.name}")
                count += 1
        except Exception as e:
            print(f"❌ 出错: {md_file.name} -> {e}")
    print(f"\n✅ 处理完成，共净化了 {count} 个文件。")

if __name__ == "__main__":
    import sys
    # 如果你在 WSL 里，确保路径正确，比如 /mnt/c/Users/xxx/Documents/Notes
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    process_vault(target)
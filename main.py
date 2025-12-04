import os
import re
from pathlib import Path

# --- 配置 ---
# 请根据您的实际路径修改这里
TARGET_DIR = 'temp_dir/markdown/'

def process_markdown_files(directory: str):
    """
    遍历指定目录下的所有 Markdown 文件，
    删除 ```rust 代码块中所有以 # 开头（忽略前导空格）的行。
    """
    print(f"--- 🚀 开始处理目录: {directory} ---")
    
    path = Path(directory)
    if not path.is_dir():
        print(f"错误：目录不存在或不是有效目录: {directory}")
        return

    # 状态变量：标记是否在 Rust 代码块内
    in_rust_code_block = False
    
    # 遍历所有 .md 文件
    for filepath in path.glob('*.md'):
        print(f"正在处理文件: {filepath.name}")
        
        try:
            original_text = filepath.read_text(encoding='utf-8')
            new_lines = []
            
            for line in original_text.splitlines():
                stripped_line = line.strip()

                # 1. 检查代码块的开始和结束
                if stripped_line.startswith('```'):
                    # 启动状态：检查是否是 rust 代码块 (包括 ```rust,ignore 等)
                    if stripped_line.startswith('```rust'):
                        in_rust_code_block = True
                    # 关闭状态：代码块结束
                    elif stripped_line == '```' and in_rust_code_block:
                        in_rust_code_block = False
                    
                    new_lines.append(line)
                    continue

                # 2. 核心处理逻辑：如果在 Rust 代码块内
                if in_rust_code_block:
                    # 检查行首（忽略前导空白符）是否是 #
                    if line.lstrip().startswith('#'):
                        continue  # 找到带 # 的行，跳过（即删除）
                
                # 如果没有被跳过（非代码块行，或代码块内但没有 #），则保留该行
                new_lines.append(line)

            # 写入修改后的内容
            filepath.write_text('\n'.join(new_lines), encoding='utf-8')
            print(f"  -> {filepath.name} 处理完毕。")

        except Exception as e:
            print(f"处理 {filepath.name} 时发生错误: {e}")

    print("--- ✅ 所有文件处理完成 ---")


if __name__ == '__main__':
    # 确保您在运行前已经执行了 mdbook build --dest-dir temp_dir
    process_markdown_files(TARGET_DIR)